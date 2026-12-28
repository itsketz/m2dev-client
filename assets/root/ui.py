import app
import ime
import grp
import snd
import wndMgr
import item
import skill
import localeInfo
import dbg
import os
# MARK_BUG_FIX
import guild
# END_OF_MARK_BUG_FIX

from _weakref import proxy

# [C-DESIGN-b] Farben als 24-Bit-Hex (Website-Palette) -> grp.GenerateColor liefert einen vorzeichenbehafteten
# Wert, der sicher durch PyTuple_GetInteger/PyLong_AsLong (32 Bit unter Win32) geht; gepackte 0xff...-Literale nicht.
def HexColor(rgb, alpha = 1.0):
	return grp.GenerateColor((((rgb >> 16) & 0xff) + 0.5) / 255.0, (((rgb >> 8) & 0xff) + 0.5) / 255.0, ((rgb & 0xff) + 0.5) / 255.0, alpha)

BACKGROUND_COLOR = HexColor(0x0f0d0c)
DARK_COLOR = HexColor(0x0a0908)
BRIGHT_COLOR = HexColor(0x4a443e)

SELECT_COLOR = HexColor(0xc8231b, 0.35)

# [C-DESIGN-b] SlotBar/Bar3D (Eingabefelder, Bildlaufrinne): eingelassen wie die Website-Eingabefelder
SLOT3D_DARK_COLOR = HexColor(0x0a0908)
SLOT3D_LIGHT_COLOR = HexColor(0x4a443e)
SLOT3D_FILL_COLOR = HexColor(0x0f0d0c)

WHITE_COLOR = grp.GenerateColor(1.0, 1.0, 1.0, 0.5)
HALF_WHITE_COLOR = grp.GenerateColor(1.0, 1.0, 1.0, 0.2)

createToolTipWindowDict = {}
def RegisterCandidateWindowClass(candidateWindowClass):
	EditLine.candidateWindowClassDict=candidateWindowClass
def RegisterToolTipWindow(type, createToolTipWindow):
	createToolTipWindowDict[type]=createToolTipWindow

app.SetDefaultFontName(localeInfo.UI_DEF_FONT)

# [C-DESIGN-f] Titelschrift der Fenster: Schluessel UI_TITLE_FONT (locale_game.txt, z. B. "Cinzel:13"; ru/gr/ae Tahoma).
# Cinzel (SIL OFL 1.1) liegt als fonts/cinzel.ttf neben der Metin2.exe (nicht im Pack). Fehlt die Datei oder der
# Schluessel, bleibt die normale Schrift - sonst wuerde der Titel ohne Schrift gar nicht gezeichnet.
TITLE_TEXT_RGB = (0.9569, 0.9490, 0.9333) # --silver-hi #f4f2ee
def GetTitleFontName():
	name = getattr(localeInfo, "UI_TITLE_FONT", "")
	if not name:
		return localeInfo.UI_DEF_FONT
	face = name.split(":")[0].strip().lower()
	if face not in ("tahoma", "arial", "verdana", "gulim") and not os.path.exists("fonts/%s.ttf" % face):
		return localeInfo.UI_DEF_FONT
	return name

def FitTitleFont(textLine, maxWidth, hoverParent = None):
	# [C-DESIGN-f] Cinzel ist ~10 % breiter als Tahoma: passt ein Titel nicht neben den Schliessen-Knopf,
	# bekommt nur dieser Titel die normale Schrift (Text danach neu setzen, damit neu gesetzt wird).
	# [C-DESIGN-j] wieder breiter (TitleBar.SetWidth): zurueck zur Titelschrift; passt er auch in der normalen
	# Schrift nicht: "..." + voller Titel als Tooltip.
	text = textLine.GetFullText()
	textLine.UpdateRect()
	want = getattr(textLine, "sw2TitleFont", None)
	if want and getattr(textLine, "fontName", None) != want:
		textLine.SetFontName(want)
		textLine.SetText("")
		textLine.SetText(text)
	elif textLine.sw2FullText is not None:
		textLine.SetMaxWidth(None)
	(width, height) = textLine.GetTextSize()
	if width > maxWidth and getattr(textLine, "fontName", localeInfo.UI_DEF_FONT) != localeInfo.UI_DEF_FONT:
		textLine.SetFontName(localeInfo.UI_DEF_FONT)
		textLine.SetText("") # gleicher Text wuerde sonst nicht neu gesetzt (CGraphicTextInstance::SetValue)
		textLine.SetText(text)
		(width, height) = textLine.GetTextSize()
	if width > maxWidth and maxWidth > 0:
		textLine.SetMaxWidth(maxWidth, hoverParent)

## Window Manager Event List##
##############################
## "OnMouseLeftButtonDown"
## "OnMouseLeftButtonUp"
## "OnMouseLeftButtonDoubleClick"
## "OnMouseRightButtonDown"
## "OnMouseRightButtonUp"
## "OnMouseRightButtonDoubleClick"
## "OnMouseDrag"
## "OnSetFocus"
## "OnKillFocus"
## "OnMouseOverIn"
## "OnMouseOverOut"
## "OnRender"
## "OnUpdate"
## "OnKeyDown"
## "OnKeyUp"
## "OnTop"
## "OnIMEUpdate" ## IME Only
## "OnIMETab"	## IME Only
## "OnIMEReturn" ## IME Only
##############################
## Window Manager Event List##


class __mem_func__:
	class __noarg_call__:
		def __init__(self, cls, obj, func):
			self.cls=cls
			self.obj=proxy(obj)
			self.func=proxy(func)

		def __call__(self, *arg):
			return self.func(self.obj)

	class __arg_call__:
		def __init__(self, cls, obj, func):
			self.cls=cls
			self.obj=proxy(obj)
			self.func=proxy(func)

		def __call__(self, *arg):
			return self.func(self.obj, *arg)

	def __init__(self, mfunc):
		if mfunc.__func__.__code__.co_argcount>1:
			self.call=__mem_func__.__arg_call__(mfunc.__self__.__class__, mfunc.__self__, mfunc.__func__)
		else:
			self.call=__mem_func__.__noarg_call__(mfunc.__self__.__class__, mfunc.__self__, mfunc.__func__)

	def __call__(self, *arg):
		return self.call(*arg)


class Window(object):
	def NoneMethod(cls):
		pass

	NoneMethod = classmethod(NoneMethod)

	def __init__(self, layer = "UI"):
		self.hWnd = None
		self.parentWindow = 0
		self.onMouseLeftButtonUpEvent = None
		self.RegisterWindow(layer)
		self.Hide()

	def __del__(self):
		if wndMgr and self.hWnd:
			wndMgr.Destroy(self.hWnd)

	def RegisterWindow(self, layer):
		self.hWnd = wndMgr.Register(self, layer)

	def Destroy(self):
		pass

	def GetWindowHandle(self):
		return self.hWnd

	def AddFlag(self, style):
		wndMgr.AddFlag(self.hWnd, style)

	def IsRTL(self):
		return wndMgr.IsRTL(self.hWnd)

	def SetWindowName(self, Name):
		wndMgr.SetName(self.hWnd, Name)

	def GetWindowName(self):
		return wndMgr.GetName(self.hWnd)

	def SetParent(self, parent):		
		wndMgr.SetParent(self.hWnd, parent.hWnd)

	def SetParentProxy(self, parent):
		self.parentWindow=proxy(parent)
		wndMgr.SetParent(self.hWnd, parent.hWnd)

	def GetParentProxy(self):
		return self.parentWindow

	def SetPickAlways(self):
		wndMgr.SetPickAlways(self.hWnd)

	def SetWindowHorizontalAlignLeft(self):
		wndMgr.SetWindowHorizontalAlign(self.hWnd, wndMgr.HORIZONTAL_ALIGN_LEFT)

	def SetWindowHorizontalAlignCenter(self):
		wndMgr.SetWindowHorizontalAlign(self.hWnd, wndMgr.HORIZONTAL_ALIGN_CENTER)

	def SetWindowHorizontalAlignRight(self):
		wndMgr.SetWindowHorizontalAlign(self.hWnd, wndMgr.HORIZONTAL_ALIGN_RIGHT)

	def SetWindowVerticalAlignTop(self):
		wndMgr.SetWindowVerticalAlign(self.hWnd, wndMgr.VERTICAL_ALIGN_TOP)

	def SetWindowVerticalAlignCenter(self):
		wndMgr.SetWindowVerticalAlign(self.hWnd, wndMgr.VERTICAL_ALIGN_CENTER)

	def SetWindowVerticalAlignBottom(self):
		wndMgr.SetWindowVerticalAlign(self.hWnd, wndMgr.VERTICAL_ALIGN_BOTTOM)

	def SetTop(self):
		wndMgr.SetTop(self.hWnd)

	def Show(self):
		wndMgr.Show(self.hWnd)

	def Hide(self):
		wndMgr.Hide(self.hWnd)

	def Lock(self):
		wndMgr.Lock(self.hWnd)

	def Unlock(self):
		wndMgr.Unlock(self.hWnd)

	def IsShow(self):
		return wndMgr.IsShow(self.hWnd)

	def UpdateRect(self):
		wndMgr.UpdateRect(self.hWnd)

	def SetSize(self, width, height):
		wndMgr.SetWindowSize(self.hWnd, width, height)

	def GetWidth(self):
		return wndMgr.GetWindowWidth(self.hWnd)

	def GetHeight(self):
		return wndMgr.GetWindowHeight(self.hWnd)

	def GetLocalPosition(self):
		return wndMgr.GetWindowLocalPosition(self.hWnd)

	def GetGlobalPosition(self):
		return wndMgr.GetWindowGlobalPosition(self.hWnd)

	def GetMouseLocalPosition(self):
		return wndMgr.GetMouseLocalPosition(self.hWnd)

	def GetRect(self):
		return wndMgr.GetWindowRect(self.hWnd)

	def SetPosition(self, x, y):
		wndMgr.SetWindowPosition(self.hWnd, int(x), int(y))

	def SetCenterPosition(self, x = 0, y = 0):
		center_x = (wndMgr.GetScreenWidth() - self.GetWidth()) // 2 + int(x)
		center_y = (wndMgr.GetScreenHeight() - self.GetHeight()) // 2 + int(y)
		self.SetPosition(center_x, center_y)

	def IsFocus(self):
		return wndMgr.IsFocus(self.hWnd)

	def SetFocus(self):
		wndMgr.SetFocus(self.hWnd)

	def KillFocus(self):
		wndMgr.KillFocus(self.hWnd)

	def GetChildCount(self):
		return wndMgr.GetChildCount(self.hWnd)

	def IsIn(self):
		return wndMgr.IsIn(self.hWnd)

	def SetOnMouseLeftButtonUpEvent(self, event):
		self.onMouseLeftButtonUpEvent = event
		
	def OnMouseLeftButtonUp(self):
		if self.onMouseLeftButtonUpEvent:
			self.onMouseLeftButtonUpEvent()

	def EnableScissorRect(self):
		wndMgr.EnableScissorRect(self.hWnd)
		
	def DisableScissorRect(self):
		wndMgr.DisableScissorRect(self.hWnd)
		
	def IsScissorRectEnabled(self):
		return wndMgr.IsScissorRectEnabled(self.hWnd)

class ListBoxEx(Window):

	class Item(Window):
		def __init__(self):
			Window.__init__(self)

		def __del__(self):
			Window.__del__(self)

		def SetParent(self, parent):
			Window.SetParent(self, parent)
			self.parent=proxy(parent)

		def OnMouseLeftButtonDown(self):
			self.parent.SelectItem(self)

		def OnRender(self):
			if self.parent.GetSelectedItem()==self:
				self.OnSelectedRender()

		def OnSelectedRender(self):
			x, y = self.GetGlobalPosition()
			grp.SetColor(grp.GenerateColor(0.0, 0.0, 0.7, 0.7))
			grp.RenderBar(x, y, self.GetWidth(), self.GetHeight())

	def __init__(self):
		Window.__init__(self)

		self.viewItemCount=10
		self.basePos=0
		self.itemHeight=16
		self.itemStep=20
		self.selItem=0
		self.itemList=[]
		self.onSelectItemEvent = lambda *arg: None

		if app.IsRTL():
			self.itemWidth=130
		else:
			self.itemWidth=100

		self.scrollBar=None
		self.__UpdateSize()

	def __del__(self):
		Window.__del__(self)

	def __UpdateSize(self):
		height=self.itemStep*self.__GetViewItemCount()

		self.SetSize(self.itemWidth, height)

	def IsEmpty(self):
		if len(self.itemList)==0:
			return 1
		return 0

	def SetItemStep(self, itemStep):
		self.itemStep=itemStep
		self.__UpdateSize()

	def SetItemSize(self, itemWidth, itemHeight):
		self.itemWidth=itemWidth
		self.itemHeight=itemHeight
		self.__UpdateSize()

	def SetViewItemCount(self, viewItemCount):
		self.viewItemCount=viewItemCount

	def SetSelectEvent(self, event):
		self.onSelectItemEvent = event

	def SetBasePos(self, basePos):
		for oldItem in self.itemList[self.basePos:self.basePos+self.viewItemCount]:
			oldItem.Hide()

		self.basePos=basePos

		pos=basePos
		for newItem in self.itemList[self.basePos:self.basePos+self.viewItemCount]:
			(x, y)=self.GetItemViewCoord(pos, newItem.GetWidth())
			newItem.SetPosition(x, y)
			newItem.Show()
			pos+=1

	def GetItemIndex(self, argItem):
		return self.itemList.index(argItem)

	def GetSelectedItem(self):
		return self.selItem

	def SelectIndex(self, index):

		if index >= len(self.itemList) or index < 0:
			self.selItem = None
			return

		try:
			self.selItem=self.itemList[index]
		except:
			pass

	def SelectItem(self, selItem):
		self.selItem=selItem
		self.onSelectItemEvent(selItem)

	def RemoveAllItems(self):
		self.selItem=None
		self.itemList=[]

		if self.scrollBar:
			self.scrollBar.SetPos(0)

	def RemoveItem(self, delItem):
		if delItem==self.selItem:
			self.selItem=None

		self.itemList.remove(delItem)

	def AppendItem(self, newItem):
		newItem.SetParent(self)
		newItem.SetSize(self.itemWidth, self.itemHeight)

		pos=len(self.itemList)
		if self.__IsInViewRange(pos):
			(x, y)=self.GetItemViewCoord(pos, newItem.GetWidth())
			newItem.SetPosition(x, y)
			newItem.Show()
		else:
			newItem.Hide()

		self.itemList.append(newItem)

	def SetScrollBar(self, scrollBar):
		scrollBar.SetScrollEvent(__mem_func__(self.__OnScroll))
		self.scrollBar=scrollBar

	def __OnScroll(self):
		self.SetBasePos(int(self.scrollBar.GetPos()*self.__GetScrollLen()))

	def __GetScrollLen(self):
		scrollLen=self.__GetItemCount()-self.__GetViewItemCount()
		if scrollLen<0:
			return 0

		return scrollLen

	def __GetViewItemCount(self):
		return self.viewItemCount

	def __GetItemCount(self):
		return len(self.itemList)

	def GetItemViewCoord(self, pos, itemWidth):
		if app.IsRTL():
			return (self.GetWidth()-itemWidth-10, (pos-self.basePos)*self.itemStep)
		else:
			return (0, (pos-self.basePos)*self.itemStep)

	def __IsInViewRange(self, pos):
		if pos<self.basePos:
			return 0
		if pos>=self.basePos+self.viewItemCount:
			return 0
		return 1

class CandidateListBox(ListBoxEx):

	HORIZONTAL_MODE = 0
	VERTICAL_MODE = 1

	class Item(ListBoxEx.Item):
		def __init__(self, text):
			ListBoxEx.Item.__init__(self)

			self.textBox=TextLine()
			self.textBox.SetParent(self)
			self.textBox.SetText(text)
			self.textBox.Show()

		def __del__(self):
			ListBoxEx.Item.__del__(self)

	def __init__(self, mode = HORIZONTAL_MODE):
		ListBoxEx.__init__(self)
		self.itemWidth=32
		self.itemHeight=32
		self.mode = mode

	def __del__(self):
		ListBoxEx.__del__(self)

	def SetMode(self, mode):
		self.mode = mode

	def AppendItem(self, newItem):
		ListBoxEx.AppendItem(self, newItem)

	def GetItemViewCoord(self, pos):
		if self.mode == self.HORIZONTAL_MODE:
			return ((pos-self.basePos)*self.itemStep, 0)
		elif self.mode == self.VERTICAL_MODE:
			return (0, (pos-self.basePos)*self.itemStep)


class TextLine(Window):
	def __init__(self):
		Window.__init__(self)
		self.max = 0

		# MR-15: Multiline dialog messages
		self.extraLines = []
		self.textHAlign = None
		self.textVAlign = None
		# MR-15: -- END OF -- Multiline dialog messages

		self.sw2FullText = None # [C-DESIGN-j] gekuerzt (SetMaxWidth): voller Text
		self.sw2Hover = None

		self.SetFontName(localeInfo.UI_DEF_FONT)

	def __del__(self):
		Window.__del__(self)

	def RegisterWindow(self, layer):
		self.hWnd = wndMgr.RegisterTextLine(self, layer)

	def SetMax(self, max):
		wndMgr.SetMax(self.hWnd, max)

	def SetLimitWidth(self, width):
		wndMgr.SetLimitWidth(self.hWnd, width)

	def SetMultiLine(self):
		wndMgr.SetMultiLine(self.hWnd, True)

	def SetHorizontalAlignLeft(self):
		# MR-15: Multiline dialog messages
		self.textHAlign = "left"
		# MR-15: -- END OF -- Multiline dialog messages

		wndMgr.SetHorizontalAlign(self.hWnd, wndMgr.TEXT_HORIZONTAL_ALIGN_LEFT)

	def SetHorizontalAlignRight(self):
		# MR-15: Multiline dialog messages
		self.textHAlign = "right"
		# MR-15: -- END OF -- Multiline dialog messages

		wndMgr.SetHorizontalAlign(self.hWnd, wndMgr.TEXT_HORIZONTAL_ALIGN_RIGHT)

	def SetHorizontalAlignCenter(self):
		# MR-15: Multiline dialog messages
		self.textHAlign = "center"
		# MR-15: -- END OF -- Multiline dialog messages

		wndMgr.SetHorizontalAlign(self.hWnd, wndMgr.TEXT_HORIZONTAL_ALIGN_CENTER)

	def SetVerticalAlignTop(self):
		# MR-15: Multiline dialog messages
		self.textVAlign = "top"
		# MR-15: -- END OF -- Multiline dialog messages

		wndMgr.SetVerticalAlign(self.hWnd, wndMgr.TEXT_VERTICAL_ALIGN_TOP)

	def SetVerticalAlignBottom(self):
		# MR-15: Multiline dialog messages
		self.textVAlign = "bottom"
		# MR-15: -- END OF -- Multiline dialog messages

		wndMgr.SetVerticalAlign(self.hWnd, wndMgr.TEXT_VERTICAL_ALIGN_BOTTOM)

	def SetVerticalAlignCenter(self):
		# MR-15: Multiline dialog messages
		self.textVAlign = "center"
		# MR-15: -- END OF -- Multiline dialog messages

		wndMgr.SetVerticalAlign(self.hWnd, wndMgr.TEXT_VERTICAL_ALIGN_CENTER)

	def SetSecret(self, Value=True):
		wndMgr.SetSecret(self.hWnd, Value)

	def SetOutline(self, Value=True):
		wndMgr.SetOutline(self.hWnd, Value)

	def SetBaseDirectionAuto(self):
		wndMgr.SetBaseDirection(self.hWnd, wndMgr.TEXT_BASEDIR_AUTO)

	def SetBaseDirectionLTR(self):
		wndMgr.SetBaseDirection(self.hWnd, wndMgr.TEXT_BASEDIR_LTR)

	def SetBaseDirectionRTL(self):
		wndMgr.SetBaseDirection(self.hWnd, wndMgr.TEXT_BASEDIR_RTL)

	def SetFeather(self, value=True):
		wndMgr.SetFeather(self.hWnd, value)

	def SetFontName(self, fontName):
		# MR-15: Multiline dialog messages
		self.fontName = fontName
		# MR-15: -- END OF -- Multiline dialog messages

		wndMgr.SetFontName(self.hWnd, fontName)

	def SetDefaultFontName(self):
		wndMgr.SetFontName(self.hWnd, localeInfo.UI_DEF_FONT)

	def SetFontColor(self, red, green, blue):
		wndMgr.SetFontColor(self.hWnd, red, green, blue)

	def SetPackedFontColor(self, color):
		wndMgr.SetFontColor(self.hWnd, color)

	def SetText(self, text):
		if self.sw2FullText is not None: # [C-DESIGN-j] neuer Text: Kuerzung aufheben
			self.sw2FullText = None
			if self.sw2Hover:
				self.sw2Hover.Hide()

		# MR-15: Multiline dialog messages
		for line in self.extraLines:
			line.Hide()

		self.extraLines = []

		if not text:
			wndMgr.SetText(self.hWnd, "")
			return

		if "\\n" in text or "/n" in text:
			parts = text.replace("\\n", "\n").replace("/n", "\n").split("\n")
			parts = [p.strip(" ") for p in parts]

			wndMgr.SetText(self.hWnd, parts[0])

			if len(parts) > 1:
				LINE_HEIGHT = 20

				for i, part in enumerate(parts[1:], 1):
					extra = TextLine()
					extra.SetParent(self)
					extra.SetFontName(self.fontName)

					if self.textHAlign == "center":
						extra.SetHorizontalAlignCenter()
					elif self.textHAlign == "right":
						extra.SetHorizontalAlignRight()

					if self.textVAlign == "center":
						extra.SetVerticalAlignCenter()
					elif self.textVAlign == "bottom":
						extra.SetVerticalAlignBottom()

					extra.SetPosition(0, LINE_HEIGHT * i)
					extra.SetText(part)
					extra.Show()
					self.extraLines.append(extra)
		else:
			wndMgr.SetText(self.hWnd, text)

	def GetText(self):
		text = wndMgr.GetText(self.hWnd)

		for line in self.extraLines:
			text += "\n" + wndMgr.GetText(line.hWnd)

		return text
	# MR-15: -- END OF -- Multiline dialog messages

	def GetTextSize(self):
		return wndMgr.GetTextSize(self.hWnd)

	def GetFullText(self):
		# [C-DESIGN-j] voller Text auch nach SetMaxWidth
		return self.sw2FullText if self.sw2FullText is not None else self.GetText()

	def SetMaxWidth(self, width, hoverParent = None):
		"""[C-DESIGN-j] Notfall: hoechstens width Pixel breit, Text mit "..." gekuerzt, voller Text als Tooltip ueber
		dem sichtbaren Text. None = wieder voller Text. Nur einzeilige Texte (MR-15-Zeilen bleiben unveraendert)."""
		if self.extraLines:
			return
		if self.sw2FullText is not None:
			full = self.sw2FullText
			self.sw2FullText = None
			wndMgr.SetText(self.hWnd, full)
			if self.sw2Hover:
				self.sw2Hover.Hide()
		if width is None:
			return
		full = wndMgr.GetText(self.hWnd)
		width = int(width)
		if not full or self.GetTextSize()[0] <= width:
			return
		lo, hi = 0, len(full)
		while lo < hi:
			mid = (lo + hi + 1) // 2
			wndMgr.SetText(self.hWnd, full[:mid].rstrip() + "...")
			if self.GetTextSize()[0] <= width:
				lo = mid
			else:
				hi = mid - 1
		wndMgr.SetText(self.hWnd, full[:lo].rstrip() + "..." if lo > 0 else "...")
		self.sw2FullText = full
		self.__ShowHover(hoverParent)

	def __ShowHover(self, hoverParent):
		parent = hoverParent or self.parentWindow
		if not parent or not hasattr(parent, "hWnd"):
			return
		try:
			(tw, th) = self.GetTextSize()
			(gx, gy) = self.GetGlobalPosition()
			(px, py) = parent.GetGlobalPosition()
		except (ReferenceError, AttributeError):
			return
		al = self.textHAlign or "left"
		if al == "center":
			gx -= tw // 2
		elif (al == "right") != bool(app.IsRTL()):
			gx -= tw
		if self.textVAlign == "center":
			gy -= th // 2
		if not self.sw2Hover:
			self.sw2Hover = _TextHover()
			self.sw2Hover.SetParent(parent)
		self.sw2Hover.SetSize(max(1, tw), max(th, 12))
		self.sw2Hover.SetPosition(gx - px, gy - py)
		self.sw2Hover.SetToolTipText(self.sw2FullText)
		self.sw2Hover.Show()

class EmptyCandidateWindow(Window):
	def __init__(self):
		Window.__init__(self)

	def __del__(self):
		Window.__init__(self)

	def Load(self):
		pass

	def SetCandidatePosition(self, x, y, textCount):
		pass

	def Clear(self):
		pass

	def Append(self, text):
		pass

	def Refresh(self):
		pass

	def Select(self):
		pass

class EditLine(TextLine):
	candidateWindowClassDict = {}

	def __init__(self):
		TextLine.__init__(self)

		self.eventReturn = Window.NoneMethod
		self.eventEscape = Window.NoneMethod
		self.eventTab = None
		self.numberMode = False
		self.useIME = True
		self.secretMode = False

		self.candidateWindowClass = None
		self.candidateWindow = None

		self.readingWnd = ReadingWnd()
		self.readingWnd.Hide()


	def __del__(self):
		TextLine.__del__(self)

		self.eventReturn = Window.NoneMethod
		self.eventEscape = Window.NoneMethod
		self.eventTab = None

	def __SetCandidateClass(self, candidateWindowClass):
		if self.candidateWindowClass==candidateWindowClass:
			return

		self.candidateWindowClass = candidateWindowClass
		self.candidateWindow = self.candidateWindowClass()
		self.candidateWindow.Load()
		self.candidateWindow.Hide()

	def RegisterWindow(self, layer):
		self.hWnd = wndMgr.RegisterTextLine(self, layer)

	def SAFE_SetReturnEvent(self, event):
		self.eventReturn = __mem_func__(event)

	def SetReturnEvent(self, event):
		self.eventReturn = event

	def SetEscapeEvent(self, event):
		self.eventEscape = event

	def SetTabEvent(self, event):
		self.eventTab = event

	def SetMax(self, max):
		self.max = max
		wndMgr.SetMax(self.hWnd, self.max)
		ime.SetMax(self.max)
		self.SetUserMax(self.max)
		
	def SetUserMax(self, max):
		self.userMax = max
		ime.SetUserMax(self.userMax)

	def SetNumberMode(self):
		self.numberMode = True

	#def AddExceptKey(self, key):
	#	ime.AddExceptKey(key)

	#def ClearExceptKey(self):
	#	ime.ClearExceptKey()

	def SetIMEFlag(self, flag):
		self.useIME = flag

	def SetSecretMode(self, flag):
		self.secretMode = flag

	def SetText(self, text):
		wndMgr.SetText(self.hWnd, text)

		if self.IsFocus():
			ime.SetText(text)

	def Enable(self):
		wndMgr.ShowCursor(self.hWnd)

	def Disable(self):
		wndMgr.HideCursor(self.hWnd)

	def SetEndPosition(self):
		ime.MoveEnd()

	def OnSetFocus(self):
		Text = self.GetText()
		ime.SetText(Text)
		ime.SetMax(self.max)
		ime.SetUserMax(self.userMax)
		ime.SetCursorPosition(-1)
		if self.numberMode:
			ime.SetNumberMode()
		else:
			ime.SetStringMode()
		ime.SetSecretMode(self.secretMode)
		ime.EnableCaptureInput()
		if self.useIME:
			ime.EnableIME()
		else:
			ime.DisableIME()
		wndMgr.ShowCursor(self.hWnd, True)

	def OnKillFocus(self):
		self.SetText(ime.GetText())
		#self.OnIMECloseCandidateList()
		self.OnIMECloseReadingWnd()
		ime.DisableIME()
		ime.DisableCaptureInput()
		ime.SetSecretMode(0)
		wndMgr.HideCursor(self.hWnd)

	def OnIMEOpenCandidateList(self):
		self.candidateWindow.Show()
		self.candidateWindow.Clear()
		self.candidateWindow.Refresh()

		gx, gy = self.GetGlobalPosition()
		self.candidateWindow.SetCandidatePosition(gx, gy, len(self.GetText()))

		return True

	def OnIMECloseCandidateList(self):
		self.candidateWindow.Hide()
		return True

	def OnIMEOpenReadingWnd(self):
		gx, gy = self.GetGlobalPosition()
		textlen = len(self.GetText())-2
		reading = ime.GetReading()
		readinglen = len(reading)
		self.readingWnd.SetReadingPosition( gx + textlen*6-24-readinglen*6, gy )
		self.readingWnd.SetText(reading)
		if ime.GetReadingError() == 0:
			self.readingWnd.SetTextColor(0xffffffff)
		else:
			self.readingWnd.SetTextColor(0xffff0000)
		self.readingWnd.SetSize(readinglen * 6 + 4, 19)
		self.readingWnd.Show()
		return True

	def OnIMECloseReadingWnd(self):
		self.readingWnd.Hide()
		return True

	def OnIMEUpdate(self):
		snd.PlaySound("sound/ui/type.wav")
		self.SetText(ime.GetText())

	def OnIMETab(self):
		if self.eventTab:
			self.eventTab()
			return True

		return False

	def OnIMEReturn(self):
		snd.PlaySound("sound/ui/click.wav")
		self.eventReturn()

		return True

	def OnPressEscapeKey(self):
		self.eventEscape()
		return True

	def OnKeyDown(self, key):
		if app.DIK_F1 == key:
			return False
		if app.DIK_F2 == key:
			return False
		if app.DIK_F3 == key:
			return False
		if app.DIK_F4 == key:
			return False
		if app.DIK_LALT == key:
			return False
		if app.DIK_SYSRQ == key:
			return False
		if app.DIK_LCONTROL == key:
			return False
		return True

	def OnKeyUp(self, key):
		if app.DIK_F1 == key:
			return False
		if app.DIK_F2 == key:
			return False
		if app.DIK_F3 == key:
			return False
		if app.DIK_F4 == key:
			return False
		if app.DIK_LALT == key:
			return False
		if app.DIK_SYSRQ == key:
			return False
		if app.DIK_LCONTROL == key:
			return False

		return True

	def OnIMEKeyDown(self, key):		
		# Left
		if app.VK_LEFT == key:
			ime.MoveLeft()
			return True
		# Right
		if app.VK_RIGHT == key:
			ime.MoveRight()
			return True

		# Home
		if app.VK_HOME == key:
			ime.MoveHome()
			return True
		# End
		if app.VK_END == key:
			ime.MoveEnd()
			return True

		# Delete
		if app.VK_DELETE == key:
			ime.Delete()
			TextLine.SetText(self, ime.GetText())
			return True
			
		return True

	#def OnMouseLeftButtonDown(self):
	#	self.SetFocus()
	def OnMouseLeftButtonDown(self):
		if False == self.IsIn():
			return False

		self.SetFocus()
		PixelPosition = wndMgr.GetCursorPosition(self.hWnd)
		ime.SetCursorPosition(PixelPosition)

class MarkBox(Window):
	def __init__(self, layer = "UI"):
		Window.__init__(self, layer)

	def __del__(self):
		Window.__del__(self)

	def RegisterWindow(self, layer):
		self.hWnd = wndMgr.RegisterMarkBox(self, layer)

	def Load(self):
		wndMgr.MarkBox_Load(self.hWnd)

	def SetScale(self, scale):
		wndMgr.MarkBox_SetScale(self.hWnd, scale)

	def SetIndex(self, guildID):
		MarkID = guild.GuildIDToMarkID(guildID)
		wndMgr.MarkBox_SetImageFilename(self.hWnd, guild.GetMarkImageFilenameByMarkID(MarkID))
		wndMgr.MarkBox_SetIndex(self.hWnd, guild.GetMarkIndexByMarkID(MarkID))

	def SetAlpha(self, alpha):
		wndMgr.MarkBox_SetDiffuseColor(self.hWnd, 1.0, 1.0, 1.0, alpha)

class ImageBox(Window):
	def __init__(self, layer = "UI"):
		Window.__init__(self, layer)

		self.eventDict={}

	def __del__(self):
		Window.__del__(self)

	def RegisterWindow(self, layer):
		self.hWnd = wndMgr.RegisterImageBox(self, layer)

	def LoadImage(self, imageName):
		self.name=imageName
		wndMgr.LoadImage(self.hWnd, imageName)

		if len(self.eventDict)!=0:
			print(("LOAD IMAGE", self, self.eventDict))
			
	def LoadImageFromFile(self, imageName):
		self.name=imageName
		wndMgr.LoadImageFromFile(self.hWnd, imageName)

		if len(self.eventDict)!=0:
			print(("LOAD IMAGE", self, self.eventDict))

	def SetAlpha(self, alpha):
		wndMgr.SetDiffuseColor(self.hWnd, 1.0, 1.0, 1.0, alpha)

	def GetWidth(self):
		return wndMgr.GetWidth(self.hWnd)

	def GetHeight(self):
		return wndMgr.GetHeight(self.hWnd)

	def OnMouseOverIn(self):
		try:
			self.eventDict["MOUSE_OVER_IN"]()
		except KeyError:
			pass

	def OnMouseOverOut(self):
		try:
			self.eventDict["MOUSE_OVER_OUT"]()
		except KeyError:
			pass

	def SAFE_SetStringEvent(self, event, func):
		self.eventDict[event]=__mem_func__(func)


class ExpandedImageBox(ImageBox):
	def __init__(self, layer = "UI"):
		ImageBox.__init__(self, layer)

	def __del__(self):
		ImageBox.__del__(self)

	def RegisterWindow(self, layer):
		self.hWnd = wndMgr.RegisterExpandedImageBox(self, layer)

	def SetScale(self, xScale, yScale):
		wndMgr.SetScale(self.hWnd, xScale, yScale)

	def SetOrigin(self, x, y):
		wndMgr.SetOrigin(self.hWnd, x, y)

	def SetRotation(self, rotation):
		wndMgr.SetRotation(self.hWnd, rotation)

	def SetRenderingMode(self, mode):
		wndMgr.SetRenderingMode(self.hWnd, mode)

	# [0.0, 1.0] ������ ����ŭ �ۼ�Ʈ�� �׸��� �ʴ´�.
	def SetRenderingRect(self, left, top, right, bottom):
		wndMgr.SetRenderingRect(self.hWnd, left, top, right, bottom)

	def SetPercentage(self, curValue, maxValue):
		if maxValue:
			self.SetRenderingRect(0.0, 0.0, -1.0 + float(curValue) / float(maxValue), 0.0)
		else:
			self.SetRenderingRect(0.0, 0.0, 0.0, 0.0)

	def GetWidth(self):
		return wndMgr.GetWindowWidth(self.hWnd)

	def GetHeight(self):
		return wndMgr.GetWindowHeight(self.hWnd)

class AniImageBox(Window):
	def __init__(self, layer = "UI"):
		Window.__init__(self, layer)

	def __del__(self):
		Window.__del__(self)

	def RegisterWindow(self, layer):
		self.hWnd = wndMgr.RegisterAniImageBox(self, layer)

	def SetDelay(self, delay):
		wndMgr.SetDelay(self.hWnd, delay)

	def AppendImage(self, filename):
		wndMgr.AppendImage(self.hWnd, filename)

	def SetPercentage(self, curValue, maxValue):
		wndMgr.SetRenderingRect(self.hWnd, 0.0, 0.0, -1.0 + float(curValue) / float(maxValue), 0.0)

	def OnEndFrame(self):
		pass

# [C-DESIGN-i] Knoepfe wachsen mit ihrem Text (Auftrag 28.12.2026 13:31): passt die Beschriftung (+ je Seite
# BUTTON_TEXT_PAD) nicht in das Knopfbild, wird der Knopf breiter gezeichnet (C++ CButton::RenderStretched: linke und
# rechte Bildhaelfte bleiben, ein Streifen aus der Mitte wird wiederholt). Passt der Text, bleibt alles wie vorher.
# Ohne neue Metin2.exe (wndMgr kennt SetButtonStretchWidth nicht) bleibt das alte Verhalten.
BUTTON_TEXT_PAD = 3
BUTTON_EDGE_MARGIN = 6
BUTTON_ROW_GAP = 2
BUTTON_STRETCH = hasattr(wndMgr, "SetButtonStretchWidth") and hasattr(wndMgr, "GetButtonVisualWidth")

def ButtonGrowWidth(textWidth, imageWidth):
	# [C-DESIGN-i] zusaetzliche Breite (gerade Zahl, damit der Text mittig bleibt); 0 = Text passt
	need = int(textWidth) + 2 * BUTTON_TEXT_PAD
	if imageWidth <= 0 or need <= imageWidth:
		return 0
	grow = need - imageWidth
	return grow + (grow & 1)

def LayoutButtonRow(buttons, obstacles, parentWidth):
	"""[C-DESIGN-i] Eine Zeile Knoepfe neu verteilen (reine Rechnung, ohne wndMgr - auch von tools/design/button_fit.py
	genutzt). buttons: [(left, width, newWidth), ...] beschriftete Knoepfe einer Zeile in Elternkoordinaten (left/width =
	Lage/Breite des Bildes, newWidth = mit Text); obstacles: [(left, width) oder (left, width, isText), ...] andere Fenster derselben Zeile
	(isText: Beschriftung - ragt sie schon vorher in einen Knopf hinein, gilt dessen alte linke Kante als Grenze).
	1. Jeder gewachsene Knopf waechst mittig um seine alte Mitte; liegt dann alles frei und im Elternfenster: fertig.
	2. Sonst werden die Knoepfe zwischen zwei Hindernissen als Gruppe um ihre gemeinsame Mitte gelegt (Abstaende wie
	   vorher, notfalls BUTTON_ROW_GAP) und in den freien Bereich geschoben.
	3. Reicht der Platz auch dann nicht, bekommen die gewachsenen Knoepfe den Rest gleichmaessig (caps = hoechste
	   Breite, Text wird dort mit "..." gekuerzt, der volle Text steht im Tooltip) - nie schmaler als ihr Bild.
	Rueckgabe (neue lefts, ok, caps) - ok False: gekuerzt; caps[i] None = volle Breite."""
	n = len(buttons)
	result = [b[0] for b in buttons]
	caps = [None] * n
	if not n:
		return result, True, caps
	# Knoepfe, die sich schon vorher ueberdecken, sind Alternativen (nur einer sichtbar, z. B. Kaufen/Verkaufen oder
	# Schliessen im Shop): jede ueberdeckungsfreie Gruppe wird fuer sich verteilt
	groups = []
	for i in range(n):
		for gr in groups:
			if not [1 for j in gr if buttons[i][0] < buttons[j][0] + buttons[j][1] and buttons[j][0] < buttons[i][0] + buttons[i][1]]:
				gr.append(i)
				break
		else:
			groups.append([i])
	if len(groups) > 1:
		ok = True
		for gr in groups:
			(lefts, gok, gcaps) = LayoutButtonRow([buttons[i] for i in gr], obstacles, parentWidth)
			for k, i in enumerate(gr):
				result[i] = lefts[k]
				caps[i] = gcaps[k]
			ok = ok and gok
		return result, ok, caps
	big = 1 << 30
	pw = parentWidth if parentWidth > 0 else big
	obs = []
	for o in obstacles:
		(ol, ow) = (o[0], o[1])
		if ow <= 0:
			continue
		under = [l for (l, w, nw) in buttons if ol < l + w and l < ol + ow]
		if under:
			# zu lange Beschriftung links, die schon vorher in den Knopf ragt: Knopf darf nicht weiter nach links
			if len(o) > 2 and o[2] and ol < min(under):
				obs.append((ol, min(under) - ol))
			# sonst Hintergrund (liegt schon vorher unter einem Knopf): kein Hindernis
			continue
		obs.append((ol, ow))

	def limits(first, last):
		lo = min(first[0], BUTTON_EDGE_MARGIN) if first[0] >= 0 else first[0]
		hi = pw - min(max(0, pw - (last[0] + last[1])), BUTTON_EDGE_MARGIN) if pw < big else big
		for (ol, ow) in obs:
			if ol + ow <= first[0]:
				lo = max(lo, ol + ow + min(BUTTON_ROW_GAP, first[0] - (ol + ow)))
			elif ol >= last[0] + last[1]:
				hi = min(hi, ol - min(BUTTON_ROW_GAP, ol - (last[0] + last[1])))
		return lo, hi

	order = sorted(range(n), key=lambda i: buttons[i][0])
	# Schritt 1: jeder Knopf mittig
	single = list(result)
	for i in order:
		(l, w, nw) = buttons[i]
		if nw > w:
			single[i] = l - (nw - w) // 2
	clash = False
	for a in range(n):
		la, wa = single[a], max(buttons[a][1], buttons[a][2])
		lo, hi = limits(buttons[a], buttons[a])
		if buttons[a][2] > buttons[a][1] and (la < lo or la + wa > hi):
			clash = True
		for b in range(a + 1, n):
			lb, wb = single[b], max(buttons[b][1], buttons[b][2])
			if la < lb + wb and lb < la + wa:
				clash = True
	if not clash:
		return single, True, caps

	# Schritt 2: Gruppen zwischen Hindernissen
	ok = True
	segs = []
	cur = []
	for i in order:
		if cur:
			prev = buttons[cur[-1]]
			if [1 for (ol, ow) in obs if prev[0] + prev[1] <= ol and ol + ow <= buttons[i][0]]:
				segs.append(cur)
				cur = []
		cur.append(i)
	if cur:
		segs.append(cur)
	for seg in segs:
		if not [1 for i in seg if buttons[i][2] > buttons[i][1]]:
			continue
		first, last = buttons[seg[0]], buttons[seg[-1]]
		lo, hi = limits(first, last)
		gaps = [max(0, buttons[seg[k + 1]][0] - (buttons[seg[k]][0] + buttons[seg[k]][1])) for k in range(len(seg) - 1)]
		widths = [max(buttons[i][1], buttons[i][2]) for i in seg]
		total = sum(widths) + sum(gaps)
		if total > hi - lo:
			gaps = [min(g, BUTTON_ROW_GAP) for g in gaps]
			total = sum(widths) + sum(gaps)
		start = (first[0] + last[0] + last[1] - total) // 2
		if total <= hi - lo:
			start = min(max(start, lo), hi - total)
		else:
			# Schritt 3: Rest gleichmaessig auf die gewachsenen Knoepfe (wer weniger braucht, gibt ab)
			ok = False
			budget = (hi - lo) - sum(gaps) - sum(widths[k] for k, i in enumerate(seg) if buttons[i][2] <= buttons[i][1])
			growers = sorted([k for k, i in enumerate(seg) if buttons[i][2] > buttons[i][1]], key=lambda k: widths[k])
			left_count = len(growers)
			for k in growers:
				share = budget // left_count if left_count else 0
				w = max(buttons[seg[k]][1], min(widths[k], share))
				if w < widths[k]:
					caps[seg[k]] = w
				widths[k] = w
				budget -= w
				left_count -= 1
			total = sum(widths) + sum(gaps)
			start = lo if total <= hi - lo else start
		x = start
		for k, i in enumerate(seg):
			result[i] = x
			x += widths[k] + (gaps[k] if k < len(gaps) else 0)
	return result, ok, caps

def FitButtonRows(parent):
	"""[C-DESIGN-i] Nach dem Laden eines Layouts: gewachsene Knoepfe einer Zeile gegen ihre Nachbarn verteilen."""
	if not BUTTON_STRETCH:
		return
	children = [c for c in getattr(parent, "Children", ()) if isinstance(c, Window)]
	grown = [c for c in children if isinstance(c, Button) and (c.sw2Grow > 0 or c.sw2Offset)]
	if not grown:
		if getattr(parent, "sw2Shortfall", 0):
			parent.sw2Shortfall = 0
		return
	(px, py) = parent.GetGlobalPosition()
	pw = parent.GetWidth()
	rtl = app.IsRTL()

	def rect(c):
		(gx, gy) = c.GetGlobalPosition()
		l, t, w, h = gx - px, gy - py, c.GetWidth(), c.GetHeight()
		if isinstance(c, TextLine):
			(tw, th) = c.GetTextSize()
			al = c.textHAlign or ("right" if rtl else "left")
			if al == "center":
				l -= tw // 2
			elif al == "right":
				l -= tw
			w, h = tw, max(h, th)
		return (l, t, w, h)

	done = []
	shortfall = 0
	for g in grown:
		if g in done:
			continue
		(gl, gt, gw, gh) = rect(g)
		row = [c for c in children if isinstance(c, Button) and c.ButtonText and c.sw2Base > 0 and c.IsShow()]
		row = [c for c in row if c is g or (rect(c)[1] < gt + gh and gt < rect(c)[1] + rect(c)[3])]
		if g not in row:
			row.append(g)
		done.extend(row)
		items = []
		for c in row:
			(l, t, w, h) = rect(c)
			l0 = l - c.sw2Offset  # Lage vor dem Wachsen
			items.append((l0, c.sw2Base, max(c.sw2Base, c.sw2Want)))
		obstacles = []
		for c in children:
			if c in row or not c.IsShow():
				continue
			(l, t, w, h) = rect(c)
			if w > 0 and h > 0 and t < gt + gh and gt < t + h:
				obstacles.append((l, w, isinstance(c, TextLine)))
		(lefts, ok, caps) = LayoutButtonRow(items, obstacles, pw)
		shortfall = max(shortfall, sum([items[k][2] - caps[k] for k in range(len(row)) if caps[k]]))
		for k, c in enumerate(row):
			c.SetMaxWidth(caps[k])
			c.SetLayoutOffset(lefts[k] - items[k][0])
	parent.sw2Shortfall = shortfall

def GetButtonShortfall(parent):
	"""[C-DESIGN-i] Pixel, die den Knopfzeilen unter parent (rekursiv) fehlen (dort wurde gekuerzt) - fuer einfache
	Dialoge, die sich dann verbreitern (z. B. uigameoption.py)."""
	need = getattr(parent, "sw2Shortfall", 0)
	for c in getattr(parent, "Children", ()):
		if isinstance(c, Window):
			need = max(need, GetButtonShortfall(c))
	return need

# [C-DESIGN-j] Beschriftungen und Fenstertitel passen: zu lange Beschriftungen neben Knopfzeilen/Feldern und zu lange
# Titel. Erst bekommen einfache Dialoge (LABEL_WIDEN_LAYOUTS) beim Laden mehr Breite (WidenLayoutForLabels: die Spalte
# rechts der Beschriftungen ruecken nach rechts, Fenster/Board/Titelleiste wachsen), sonst Notfall "..." + voller
# Text als Tooltip (FitLabels nach jedem Layout, TextLine.SetMaxWidth). Titel: Titelschrift, zu breit -> Tahoma
# ([C-DESIGN-f]), dann "..." + Tooltip. Reine Rechnung ohne wndMgr - auch von tools/design/label_fit.py genutzt.
TITLE_CLOSE_SPACE = 38 # Titelleiste minus Schliessen-Knopf und Luft (wie FitTitleFont seit [C-DESIGN-f])
LABEL_EDGE_MARGIN = 4 # Board-Rahmen
LABEL_GAP = 3 # Luft zwischen Beschriftung und Nachbar
LABEL_MIN_IMAGE = 24 # schmalere Bilder (Linien, Pfeile) begrenzen keine Beschriftung
LABEL_WIDEN_LAYOUTS = ("gameoptiondialog.py", "systemoptiondialog.py", "changepassworddialog.py", "passworddialog.py",
	"acceptguildwardialog.py", "declareguildwardialog.py", "changegradenamedialog.py", "marklistwindow.py",
	"privateshopbuilder.py", "selectitemwindow.py", "mallwindow.py")
LABEL_CONTAINER_TYPES = ("window", "board", "board_with_titlebar", "thinboard", "titlebar", "horizontalbar", "bar")
LABEL_VISIBLE_TYPES = ("board", "board_with_titlebar", "thinboard", "image", "expanded_image", "slotbar", "bar", "horizontalbar")
LABEL_SOLID_TYPES = ("button", "radio_button", "toggle_button", "dragbutton", "editline", "slotbar", "slot", "grid_table",
	"image", "expanded_image", "ani_image", "listbox", "listbox2", "listboxex", "scrollbar", "thin_scrollbar",
	"small_thin_scrollbar", "sliderbar", "gauge", "text", "thinboard", "bar", "box", "candidate_list")

def LabelIsPlaceholder(text):
	# Platzhalter, die der Code ersetzt ("999", "0/0", Hangul-Mustertexte): nicht messen
	text = str(text)
	for ch in text:
		if 0xac00 <= ord(ch) <= 0xd7a3:
			return True
	return not [ch for ch in text if not (ch.isdigit() or ch in " -+/%.,:")]

def LabelRoom(anchor, align, textWidth, obstacles, lo, hi):
	"""[C-DESIGN-j] Platz einer Beschriftung (reine Rechnung). anchor = Ankerpunkt, align = Richtung, in die der Text
	waechst ("left": nach rechts, "right": nach links, "center": beidseitig), obstacles = [(left, width), ...] in
	derselben Zeile (ohne Hintergrund), lo/hi = Innenkanten des Elternfensters (None = keine).
	Rueckgabe None (passt) oder die hoechste Breite (mit LABEL_GAP Luft zum Nachbarn)."""
	big = 1 << 30
	right = hi if hi is not None else big
	left = lo if lo is not None else -big
	for (ol, ow) in obstacles:
		if ow <= 0 or ol <= anchor < ol + ow:
			continue
		if ol >= anchor:
			right = min(right, ol)
		else:
			left = max(left, ol + ow)
	if align == "right":
		if textWidth <= anchor - left:
			return None
		return max(0, anchor - left - (LABEL_GAP if left > -big else 0))
	if align == "center":
		# wie GrpTextInstance: links textWidth // 2, rechts der Rest
		if textWidth // 2 <= anchor - left and textWidth - textWidth // 2 <= right - anchor:
			return None
		gap = LABEL_GAP if left > -big or right < big else 0
		return max(0, min(2 * (anchor - left - gap) + 1, 2 * (right - anchor - gap)))
	if textWidth <= right - anchor:
		return None
	return max(0, right - anchor - (LABEL_GAP if right < big else 0))

def WidenLayoutForLabels(body, nodeSize, textWidth, titleWidth):
	"""[C-DESIGN-j] Layout-Baum (dict aus uiscript) vor dem Erzeugen der Fenster: ragt eine Beschriftung in ihren
	rechten Nachbarn (oder ueber den Board-Rand) bzw. passt ein Titel nicht neben den Schliessen-Knopf, wird alles
	rechts der Trennlinie um die fehlenden Pixel verschoben und die Behaelter, die die Linie kreuzen (Fenster, Board,
	Titelleiste ...), entsprechend breiter. nodeSize(node) -> (w, h), textWidth(node) -> px, titleWidth(text) -> px.
	Rechnet in LTR - in RTL spiegelt LoadDefaultData das Ergebnis. Rueckgabe: zusaetzliche Breite (0 = nichts)."""
	recs = []
	seen = set()

	def walk(node, parent):
		if not isinstance(node, dict) or id(node) in seen:
			return
		seen.add(id(node))
		try:
			x, y = int(node.get("x", 0)), int(node.get("y", 0))
		except (TypeError, ValueError):
			x, y = 0, 0
		(w, h) = nodeSize(node)
		(pl, pt, pw, ph) = parent["rect"] if parent else (0, 0, w, h)
		hal = "center" if node.get("all_align") else node.get("horizontal_align", "left")
		val = "center" if node.get("all_align") else node.get("vertical_align", "top")
		left = pl + (pw - w) // 2 + x if hal == "center" else (pl + pw - x if hal == "right" else pl + x)
		top = pt + (ph - h) // 2 + y if val == "center" else (pt + ph - y if val == "bottom" else pt + y)
		rec = {"node" : node, "rect" : (left, top, w, h), "parent" : parent, "children" : [], "align" : hal,
			"type" : node.get("type", "window")}
		if parent:
			parent["children"].append(rec)
		recs.append(rec)
		for child in node.get("children", ()) or ():
			walk(child, rec)

	walk(body, None)
	if not recs:
		return 0
	needs = []
	for rec in recs:
		node = rec["node"]
		parent = rec["parent"]
		if rec["type"] == "board_with_titlebar" and node.get("title"):
			(l, t, w, h) = rec["rect"]
			over = titleWidth(str(node["title"])) - (w - 15 - TITLE_CLOSE_SPACE)
			if over > 0:
				needs.append((over, None))
			continue
		if rec["type"] != "text" or not parent:
			continue
		text = str(node.get("text", ""))
		if not text.strip() or LabelIsPlaceholder(text):
			continue
		if parent["type"] == "titlebar":
			if not (node.get("fontsize") or node.get("fontname")) and parent["rect"][2] > 0:
				over = titleWidth(text) - (parent["rect"][2] - TITLE_CLOSE_SPACE)
				if over > 0:
					needs.append((over, None))
			continue
		tw = textWidth(node)
		anchor = rec["rect"][0]
		align = "center" if node.get("all_align") else node.get("text_horizontal_align", "left")
		(rec["tw"], rec["talign"]) = (tw, align)
		tt = rec["rect"][1]
		if node.get("all_align") or node.get("text_vertical_align") == "center":
			tt -= 7
		obstacles = []
		for sib in parent["children"]:
			if sib is rec or sib["type"] not in LABEL_SOLID_TYPES:
				continue
			(ol, ot, ow, oh) = sib["rect"]
			if sib["type"] == "text":
				continue
			if ow <= 0 or oh <= 0 or min(tt + 14, ot + oh) - max(tt, ot) < 4:
				continue
			obstacles.append((ol, ow))
		(pl, pt, pw, ph) = parent["rect"]
		if parent["type"] in LABEL_VISIBLE_TYPES and not (pl <= anchor <= pl + pw) and pw >= LABEL_MIN_IMAGE:
			obstacles.append((pl, pw)) # Beschriftung vor ihrem Feld (z. B. Passwort-Felder)
		lo = hi = None
		for anc in [parent] + [a for a in [parent["parent"]] if a]:
			(al, at, aw, ah) = anc["rect"]
			if anc["type"] in ("board", "board_with_titlebar", "thinboard") and al + LABEL_EDGE_MARGIN <= anchor <= al + aw - LABEL_EDGE_MARGIN:
				(lo, hi) = (al + LABEL_EDGE_MARGIN, al + aw - LABEL_EDGE_MARGIN)
				break
		room = LabelRoom(anchor, align, tw, obstacles, lo, hi)
		if room is None:
			continue
		if align == "center":
			# mittig (z. B. Beschreibungszeilen): beidseitig breiter, Trennlinie in der Fenstermitte
			left = max([ol + ow for (ol, ow) in obstacles if ol + ow <= anchor] + [lo if lo is not None else anchor - tw])
			right = min([ol for (ol, ow) in obstacles if ol > anchor] + [hi if hi is not None else anchor + tw])
			over = max(tw // 2 - (anchor - left), tw - tw // 2 - (right - anchor)) + LABEL_GAP
			needs.append((2 * over, None))
		elif align == "right":
			split = max([ol + ow for (ol, ow) in obstacles if ol + ow <= anchor] + [lo if lo is not None else anchor])
			needs.append((tw + LABEL_GAP - (anchor - split), split))
		else:
			split = min([ol for (ol, ow) in obstacles if ol > anchor] + [hi if hi is not None else anchor + tw])
			needs.append((anchor + tw + LABEL_GAP - split, split))
	if not needs:
		return 0
	need = max([n for (n, s) in needs])
	need += need & 1
	splits = [s for (n, s) in needs if s is not None]
	(rl, rt, rw, rh) = recs[0]["rect"]
	split = min(splits) if splits else rl + rw // 2
	shift = {}
	widened = {}
	for rec in recs:
		(l, t, w, h) = rec["rect"]
		if rec["type"] in LABEL_CONTAINER_TYPES and "width" in rec["node"] and l < split < l + w:
			widened[id(rec)] = True
			shift[id(rec)] = 0
		elif rec["type"] != "text" and l < split < l + w:
			shift[id(rec)] = need // 2 # kreuzt die Linie (Raster, Feld): bleibt mittig im breiteren Bereich
		elif rec["type"] == "text" and (rec.get("talign") == "center" or rec["node"].get("all_align") or rec["node"].get("text_horizontal_align") == "center") \
				and l - rec.get("tw", 0) // 2 <= split <= l + rec.get("tw", 0) - rec.get("tw", 0) // 2:
			shift[id(rec)] = need // 2 # mittiger Text ueber der Linie: bleibt mittig
		elif l >= split or (rec["type"] == "text" and l == split):
			shift[id(rec)] = need
		else:
			shift[id(rec)] = 0
	for rec in recs:
		node = rec["node"]
		parent = rec["parent"]
		if id(rec) in widened:
			node["width"] = int(node["width"]) + need
		if not parent:
			continue
		auto = 0
		if id(parent) in widened:
			auto = need if rec["align"] == "right" else (need // 2 if rec["align"] == "center" else 0)
		delta = shift[id(rec)] - shift[id(parent)] - auto
		if delta:
			node["x"] = int(node.get("x", 0)) + (-delta if rec["align"] == "right" else delta)
	return need

def LayoutNodeSize(node, imageSize):
	"""[C-DESIGN-j] Groesse eines Layout-Knotens wie beim Laden (imageSize(path) -> (w, h) oder None)."""
	kind = node.get("type", "window")
	size = None
	if kind in ("button", "radio_button", "toggle_button", "dragbutton") and node.get("default_image"):
		size = imageSize(node["default_image"])
	elif kind in ("image", "expanded_image") and node.get("image"):
		size = imageSize(node["image"])
		if size and kind == "expanded_image":
			size = (int(size[0] * float(node.get("x_scale", 1.0))), int(size[1] * float(node.get("y_scale", 1.0))))
	elif kind == "ani_image" and node.get("images"):
		size = imageSize(node["images"][0])
	elif kind == "sliderbar":
		size = imageSize("d:/ymir work/ui/game/windows/sliderbar.sub") # wie SliderBar.__init__
	elif kind == "grid_table":
		try:
			size = (int(node["x_count"]) * int(node["x_step"]), int(node["y_count"]) * int(node["y_step"]))
		except (KeyError, TypeError, ValueError):
			size = None
	if size:
		return size
	try:
		return (int(node.get("width", 0)), int(node.get("height", 0)))
	except (TypeError, ValueError):
		return (0, 0)

class _LayoutMeasure:
	"""[C-DESIGN-j] Messhilfe zur Laufzeit (unsichtbare ImageBox/TextLine, Ergebnisse gemerkt)."""
	images = {}
	texts = {}

	def ImageSize(self, path):
		key = str(path).lower()
		if key not in self.images:
			img = ImageBox()
			img.LoadImage(path)
			self.images[key] = (img.GetWidth(), img.GetHeight())
			img.Hide()
		return self.images[key]

	def TextWidth(self, text, fontName):
		key = (fontName, text)
		if key not in self.texts:
			line = TextLine()
			line.SetFontName(fontName)
			width = 0
			for part in str(text).replace("\\n", "\n").replace("/n", "\n").split("\n"):
				wndMgr.SetText(line.hWnd, part.strip(" "))
				width = max(width, line.GetTextSize()[0])
			self.texts[key] = width
		return self.texts[key]

	def NodeTextWidth(self, node):
		if node.get("fontsize") == "LARGE":
			font = localeInfo.UI_DEF_FONT_LARGE
		else:
			font = node.get("fontname") or localeInfo.UI_DEF_FONT
		return self.TextWidth(node.get("text", ""), font)

	def TitleWidth(self, text):
		# Titel: Titelschrift - passt sie nach dem Verbreitern, bleibt sie (Phase-2-Aussehen)
		return self.TextWidth(text, GetTitleFontName())

def WidenScriptForLabels(body):
	measure = _LayoutMeasure()
	return WidenLayoutForLabels(body, lambda node: LayoutNodeSize(node, measure.ImageSize), measure.NodeTextWidth, measure.TitleWidth)

class _TextHover(Window):
	"""[C-DESIGN-j] unsichtbare Flaeche ueber einer gekuerzten Beschriftung: zeigt den vollen Text als Tooltip;
	Ziehen bewegt das Fenster wie vorher ("attach")."""
	def __init__(self):
		Window.__init__(self)
		self.AddFlag("attach")
		self.toolTip = None

	def __del__(self):
		Window.__del__(self)

	def SetToolTipText(self, text):
		if not self.toolTip:
			if "TEXT" not in createToolTipWindowDict:
				return
			toolTip = createToolTipWindowDict["TEXT"]()
			toolTip.SetParent(self)
			toolTip.SetSize(0, 0)
			toolTip.SetHorizontalAlignCenter()
			toolTip.SetOutline()
			toolTip.Hide()
			self.toolTip = toolTip
		self.toolTip.SetPosition(self.GetWidth() // 2, -19)
		self.toolTip.SetText(text)

	def OnMouseOverIn(self):
		if self.toolTip:
			self.toolTip.Show()

	def OnMouseOverOut(self):
		if self.toolTip:
			self.toolTip.Hide()

def FitLabels(parent):
	"""[C-DESIGN-j] Nach dem Laden eines Layouts (nach FitButtonRows): Beschriftungen, die in einen Nachbarn derselben
	Zeile oder ueber den Rand ihres sichtbaren Elternfensters ragen, mit "..." kuerzen (voller Text im Tooltip).
	Spaeteres SetText hebt das wieder auf."""
	children = [c for c in getattr(parent, "Children", ()) if isinstance(c, Window)]
	labels = [c for c in children if isinstance(c, TextLine) and not isinstance(c, EditLine) and c.IsShow()]
	if not labels or isinstance(parent, TitleBar):
		return
	(px, py) = parent.GetGlobalPosition()
	pw = parent.GetWidth()
	rtl = app.IsRTL()

	def textRect(c):
		(gx, gy) = c.GetGlobalPosition()
		(tw, th) = c.GetTextSize()
		(l, t) = (gx - px, gy - py)
		al = c.textHAlign or "left"
		if al == "center":
			l -= tw // 2
		elif (al == "right") != rtl:
			l -= tw
		if c.textVAlign == "center":
			t -= th // 2
		return (l, t, tw, max(th, 1))

	visible = isinstance(parent, (Board, ThinBoard, ImageBox, SlotBar, Bar, HorizontalBar, Button)) and pw >= LABEL_MIN_IMAGE
	solid = (Button, TextLine, ImageBox, AniImageBox, SlotBar, Bar, Box, Bar3D, SlotWindow, ListBox, ListBoxEx, ScrollBar,
		SliderBar, Gauge, ThinBoard, ComboBox)
	margin = LABEL_EDGE_MARGIN if isinstance(parent, (Board, ThinBoard)) else 0
	# Nachbarn: sichtbare Geschwister; unsichtbare Halter (Window/ScriptWindow) zaehlen nicht, wohl aber ihr Inhalt
	others = []

	def collect(window, depth):
		for c in getattr(window, "Children", ()):
			if not isinstance(c, Window) or not c.IsShow():
				continue
			if isinstance(c, solid):
				others.append(c)
			elif type(c) in (Window, ScriptWindow) and depth < 3:
				collect(c, depth + 1)
	collect(parent, 0)
	for label in labels:
		label.SetMaxWidth(None)
		text = label.GetText()
		if not text.strip() or LabelIsPlaceholder(text):
			continue
		(gx, gy) = label.GetGlobalPosition()
		anchor = gx - px
		(l, t, tw, th) = textRect(label)
		al = label.textHAlign or "left"
		if al != "center" and rtl:
			al = "left" if al == "right" else "right" # RTL: Text waechst gespiegelt (GrpTextInstance)
		align = {"left" : "left", "right" : "right", "center" : "center"}[al]
		obstacles = []
		for c in others:
			if c is label:
				continue
			if isinstance(c, TextLine) and not isinstance(c, EditLine):
				if not c.GetText().strip():
					continue
				(ol, ot, ow, oh) = textRect(c)
			else:
				(cx, cy) = c.GetGlobalPosition()
				(ol, ot, ow, oh) = (cx - px, cy - py, c.GetWidth(), c.GetHeight())
			if ow > 0 and oh > 0 and min(t + th, ot + oh) - max(t, ot) >= 4:
				obstacles.append((ol, ow))
		(lo, hi) = (None, None)
		inside = visible and 0 <= t + th // 2 <= parent.GetHeight() # Text steht im Elternfenster (nicht darunter/darueber)
		if inside and 0 <= anchor <= pw:
			(lo, hi) = (margin, pw - margin)
		elif inside:
			obstacles.append((0, pw)) # Beschriftung vor ihrem Feld
		room = LabelRoom(anchor, align, tw, obstacles, lo, hi)
		if room is not None:
			label.SetMaxWidth(room)

def FitLabelsInTree(root):
	"""[C-DESIGN-j] Wie FitLabels, aber gegen alle sichtbaren Fenster unter root (nicht nur Geschwister) - fuer
	Ueberlagerungen, deren Beschriftungen an eigenen Linien haengen (Hilfe-Fenster, root/uihelp.py)."""
	items = []
	solid = (Button, TextLine, ImageBox, AniImageBox, SlotBar, Bar, Box, Bar3D, SlotWindow, ListBox, ListBoxEx, ScrollBar,
		SliderBar, Gauge, ThinBoard, ComboBox)

	def walk(window, path):
		for c in getattr(window, "Children", ()):
			if isinstance(c, Window) and c.IsShow() and not isinstance(c, _TextHover):
				items.append((c, path))
				walk(c, path + [c])
	walk(root, [root])
	rtl = app.IsRTL()

	def rect(c):
		(gx, gy) = c.GetGlobalPosition()
		if isinstance(c, TextLine) and not isinstance(c, EditLine):
			(tw, th) = c.GetTextSize()
			al = c.textHAlign or "left"
			if al == "center":
				gx -= tw // 2
			elif (al == "right") != rtl:
				gx -= tw
			if c.textVAlign == "center":
				gy -= th // 2
			return (gx, gy, tw, max(th, 1))
		return (gx, gy, c.GetWidth(), c.GetHeight())

	for (label, path) in items:
		if not isinstance(label, TextLine) or isinstance(label, EditLine):
			continue
		label.SetMaxWidth(None)
		text = label.GetText()
		if not text.strip() or LabelIsPlaceholder(text):
			continue
		(l, t, tw, th) = rect(label)
		anchor = label.GetGlobalPosition()[0]
		al = label.textHAlign or "left"
		if al != "center" and rtl:
			al = "left" if al == "right" else "right"
		obstacles = []
		for (c, cpath) in items:
			if c is label or c in path or not isinstance(c, solid):
				continue
			if isinstance(c, TextLine) and not isinstance(c, EditLine) and not c.GetText().strip():
				continue
			(ol, ot, ow, oh) = rect(c)
			if ow > 0 and oh > 0 and min(t + th, ot + oh) - max(t, ot) >= 4:
				obstacles.append((ol, ow))
		room = LabelRoom(anchor, al, tw, obstacles, None, None)
		if room is not None:
			label.SetMaxWidth(room, path[-1])

class Button(Window):
	def __init__(self, layer = "UI"):
		Window.__init__(self, layer)

		self.eventFunc = None
		self.eventArgs = None

		self.ButtonText = None
		self.ToolTipText = None

		# [C-DESIGN-i] Wachsen mit dem Text
		self.sw2Base = 0		# Bildbreite (0 = nicht gestreckt / kein Bild)
		self.sw2Grow = 0		# zusaetzliche Breite
		self.sw2Offset = 0		# Verschiebung der linken Kante gegenueber der Lage ohne Wachsen
		self.sw2Pos = None		# Position wie vom Aufrufer gesetzt
		self.sw2Align = "left"
		self.sw2ParentHwnd = None
		self.sw2Parent = None
		self.sw2AnchorLeft = False
		self.sw2Want = 0		# Breite fuer den vollen Text
		self.sw2FullText = None	# voller Text, solange gekuerzt (SetMaxWidth)
		self.sw2CapToolTip = False

	def __del__(self):
		Window.__del__(self)

		self.eventFunc = None
		self.eventArgs = None

	def RegisterWindow(self, layer):
		self.hWnd = wndMgr.RegisterButton(self, layer)

	# [C-DESIGN-i] Lage/Elternfenster merken, damit ein gewachsener Knopf um seine alte Mitte waechst
	def SetParent(self, parent):
		Window.SetParent(self, parent)
		self.__SetSw2Parent(parent)

	def SetParentProxy(self, parent):
		Window.SetParentProxy(self, parent)
		self.__SetSw2Parent(parent)

	def __SetSw2Parent(self, parent):
		self.sw2ParentHwnd = parent.hWnd
		try:
			self.sw2Parent = proxy(parent)
		except TypeError:
			self.sw2Parent = parent  # ist schon ein proxy

	def SetWindowHorizontalAlignLeft(self):
		Window.SetWindowHorizontalAlignLeft(self)
		self.sw2Align = "left"
		self.__ApplyPosition()

	def SetWindowHorizontalAlignCenter(self):
		Window.SetWindowHorizontalAlignCenter(self)
		self.sw2Align = "center"
		self.__ApplyPosition()

	def SetWindowHorizontalAlignRight(self):
		Window.SetWindowHorizontalAlignRight(self)
		self.sw2Align = "right"
		self.__ApplyPosition()

	def SetPosition(self, x, y):
		self.sw2Pos = (int(x), int(y))
		self.__ApplyPosition()

	def GetLocalPosition(self):
		(x, y) = wndMgr.GetWindowLocalPosition(self.hWnd)
		if self.sw2Pos and (self.sw2Grow or self.sw2Offset):
			return self.sw2Pos
		return (x, y)

	def __ApplyPosition(self):
		if not self.sw2Pos:
			return
		(x, y) = self.sw2Pos
		if self.sw2Grow or self.sw2Offset:
			if self.sw2Align == "right":
				x -= self.sw2Offset
			elif self.sw2Align == "center":
				x += self.sw2Offset + self.sw2Grow // 2
			else:
				x += self.sw2Offset
		wndMgr.SetWindowPosition(self.hWnd, x, y)

	def SetGrowRight(self):
		# [C-DESIGN-i] fuer Knoepfe, die der Code selbst nebeneinander legt (x += GetWidth() + Abstand)
		self.sw2AnchorLeft = True
		if self.sw2Grow:
			self.sw2Offset = 0
			self.__ApplyPosition()

	def SetLayoutOffset(self, offset):
		# [C-DESIGN-i] von FitButtonRows: linke Kante um offset Pixel gegenueber der Lage ohne Wachsen
		self.sw2Offset = int(offset)
		self.__ApplyPosition()

	def __DefaultOffset(self):
		# mittig wachsen, im Elternfenster bleiben (gleiche Rechnung wie LayoutButtonRow ohne Nachbarn)
		if self.sw2Align == "center" or self.sw2AnchorLeft:
			# mittig ausgerichtet: die Mitte bleibt (Elternbreite steht oft erst spaeter fest, z. B. Ziel-Fenster);
			# links verankert (SetGrowRight): waechst nur nach rechts (Code legt die Knoepfe selbst nebeneinander)
			return 0 if self.sw2AnchorLeft else -(self.sw2Grow // 2)
		pw = wndMgr.GetWindowWidth(self.sw2ParentHwnd) if self.sw2ParentHwnd else 0
		left = 0
		if self.sw2Pos:
			(x, y) = self.sw2Pos
			if self.sw2Align == "right":
				left = pw - x
			elif self.sw2Align == "center":
				left = (pw - self.sw2Base) // 2 + x
			else:
				left = x
		(lefts, ok, caps) = LayoutButtonRow([(left, self.sw2Base, self.sw2Base + self.sw2Grow)], [], pw)
		return lefts[0] - left

	def SetMaxWidth(self, width):
		# [C-DESIGN-i] Notfall (FitButtonRows: Platz reicht nicht): hoechstens width Pixel breit, Text mit "..."
		# gekuerzt, voller Text im Tooltip. None = wieder voller Text.
		if not self.ButtonText or self.sw2Base <= 0:
			return
		if width is None or width >= self.sw2Want:
			if self.sw2FullText is not None:
				full = self.sw2FullText
				self.sw2FullText = None
				self.ButtonText.SetText(full)
				self.__SetGrow(ButtonGrowWidth(self.ButtonText.GetTextSize()[0], self.sw2Base))
			return
		full = self.sw2FullText if self.sw2FullText is not None else self.ButtonText.GetText()
		self.sw2FullText = full
		limit = int(width) - 2 * BUTTON_TEXT_PAD
		lo, hi = 0, len(full)
		while lo < hi:
			mid = (lo + hi + 1) // 2
			self.ButtonText.SetText(full[:mid].rstrip() + "...")
			if self.ButtonText.GetTextSize()[0] <= limit:
				lo = mid
			else:
				hi = mid - 1
		self.ButtonText.SetText(full[:lo].rstrip() + "...")
		self.__SetGrow(max(0, int(width) - self.sw2Base))
		if (not self.ToolTipText or self.sw2CapToolTip) and "TEXT" in createToolTipWindowDict:
			self.SetToolTipText(full)
			self.sw2CapToolTip = True

	def __SetGrow(self, grow):
		self.sw2Grow = grow
		wndMgr.SetButtonStretchWidth(self.hWnd, self.sw2Base + grow if grow else 0)
		self.ButtonText.SetPosition(self.GetWidth() // 2, self.GetHeight() // 2)

	def FitToText(self):
		# [C-DESIGN-i] Knopfbreite an die Beschriftung anpassen (auch bei spaeterem SetText, z. B. Sprachwechsel)
		if not BUTTON_STRETCH or not self.ButtonText:
			return
		base = wndMgr.GetButtonVisualWidth(self.hWnd)
		if base <= 0:
			return
		self.sw2FullText = None
		(tw, th) = self.ButtonText.GetTextSize()
		grow = ButtonGrowWidth(tw, base)
		self.sw2Want = base + grow
		if self.sw2CapToolTip and self.ToolTipText:
			self.ToolTipText.SetText(self.ButtonText.GetText())
		if grow != self.sw2Grow or base != self.sw2Base:
			wasGrown = self.sw2Grow
			self.sw2Base = base
			self.sw2Grow = grow
			wndMgr.SetButtonStretchWidth(self.hWnd, base + grow if grow else 0)
			self.sw2Offset = self.__DefaultOffset() if grow else 0
			self.__ApplyPosition()
			self.ButtonText.SetPosition(self.GetWidth() // 2, self.GetHeight() // 2)
			# spaeteres SetText (z. B. QuestionDialog.SetAcceptText): Nachbarn derselben Zeile mit verteilen
			parent = self.sw2Parent
			if parent is not None and self.sw2Pos and (grow or wasGrown):
				try:
					if self in getattr(parent, "Children", ()):
						FitButtonRows(parent)
				except ReferenceError:
					self.sw2Parent = None
			return
		self.ButtonText.SetPosition(self.GetWidth() // 2, self.GetHeight() // 2)

	def SetUpVisual(self, filename):
		wndMgr.SetUpVisual(self.hWnd, filename)
		if self.ButtonText:
			self.sw2Base = -1  # Bild gewechselt: neu messen
			self.FitToText()

	def SetOverVisual(self, filename):
		wndMgr.SetOverVisual(self.hWnd, filename)

	def SetDownVisual(self, filename):
		wndMgr.SetDownVisual(self.hWnd, filename)

	def SetDisableVisual(self, filename):
		wndMgr.SetDisableVisual(self.hWnd, filename)

	def GetUpVisualFileName(self):
		return wndMgr.GetUpVisualFileName(self.hWnd)

	def GetOverVisualFileName(self):
		return wndMgr.GetOverVisualFileName(self.hWnd)

	def GetDownVisualFileName(self):
		return wndMgr.GetDownVisualFileName(self.hWnd)

	def Flash(self):
		wndMgr.Flash(self.hWnd)

	def Enable(self):
		wndMgr.Enable(self.hWnd)

	def Disable(self):
		wndMgr.Disable(self.hWnd)

	def Down(self):
		wndMgr.Down(self.hWnd)

	def SetUp(self):
		wndMgr.SetUp(self.hWnd)

	def SAFE_SetEvent(self, func, *args):
		self.eventFunc = __mem_func__(func)
		self.eventArgs = args
		
	def SetEvent(self, func, *args):
		self.eventFunc = func
		self.eventArgs = args

	def SetTextColor(self, color):
		if not self.ButtonText:
			return
		self.ButtonText.SetPackedFontColor(color)

	def SetText(self, text, height = 4):

		if not self.ButtonText:
			textLine = TextLine()
			textLine.SetParent(self)
			textLine.SetPosition(self.GetWidth()/2, self.GetHeight()/2)
			textLine.SetVerticalAlignCenter()
			textLine.SetHorizontalAlignCenter()
			textLine.Show()
			self.ButtonText = textLine

		self.ButtonText.SetText(text)
		self.FitToText()

	def SetFormToolTipText(self, type, text, x, y):
		if not self.ToolTipText:		
			toolTip=createToolTipWindowDict[type]()
			toolTip.SetParent(self)
			toolTip.SetSize(0, 0)
			toolTip.SetHorizontalAlignCenter()
			toolTip.SetOutline()
			toolTip.Hide()
			toolTip.SetPosition(x + self.GetWidth()/2, y)
			self.ToolTipText=toolTip

		self.ToolTipText.SetText(text)

	def SetToolTipWindow(self, toolTip):		
		self.ToolTipText=toolTip		
		self.ToolTipText.SetParentProxy(self)

	def SetToolTipText(self, text, x=0, y = -19):
		self.SetFormToolTipText("TEXT", text, x, y)

	def CallEvent(self):
		snd.PlaySound("sound/ui/click.wav")

		if self.eventFunc:
			self.eventFunc(*self.eventArgs)

	def ShowToolTip(self):
		if self.ToolTipText:
			self.ToolTipText.Show()

	def HideToolTip(self):
		if self.ToolTipText:
			self.ToolTipText.Hide()
			
	def IsDown(self):
		return wndMgr.IsDown(self.hWnd)

class RadioButton(Button):
	def __init__(self):
		Button.__init__(self)

	def __del__(self):
		Button.__del__(self)

	def RegisterWindow(self, layer):
		self.hWnd = wndMgr.RegisterRadioButton(self, layer)

class RadioButtonGroup:
	def __init__(self):
		self.buttonGroup = []
		self.selectedBtnIdx = -1
	
	def __del__(self):
		for button, ue, de in self.buttonGroup:
			button.__del__()
 	
	def Show(self):
		for (button, selectEvent, unselectEvent) in self.buttonGroup:
			button.Show()
 	
	def Hide(self):
		for (button, selectEvent, unselectEvent) in self.buttonGroup:
			button.Hide()
 	
	def SetText(self, idx, text):
		if idx >= len(self.buttonGroup):
			return
		(button, selectEvent, unselectEvent) = self.buttonGroup[idx]
		button.SetText(text)
 	
	def OnClick(self, btnIdx):
		if btnIdx == self.selectedBtnIdx:
			return
		(button, selectEvent, unselectEvent) = self.buttonGroup[self.selectedBtnIdx]
		if unselectEvent:
			unselectEvent()
		button.SetUp()
 		
		self.selectedBtnIdx = btnIdx
		(button, selectEvent, unselectEvent) = self.buttonGroup[btnIdx]
		if selectEvent:
			selectEvent()

		button.Down()
 		
	def AddButton(self, button, selectEvent, unselectEvent):
		i = len(self.buttonGroup)
		button.SetEvent(lambda : self.OnClick(i))
		self.buttonGroup.append([button, selectEvent, unselectEvent])
		button.SetUp()

	def Create(rawButtonGroup):
		radioGroup = RadioButtonGroup()
		for (button, selectEvent, unselectEvent) in rawButtonGroup:
			radioGroup.AddButton(button, selectEvent, unselectEvent)
		
		radioGroup.OnClick(0)
		
		return radioGroup
		
	Create=staticmethod(Create)

class ToggleButton(Button):
	def __init__(self):
		Button.__init__(self)

		self.eventUp = None
		self.eventDown = None

	def __del__(self):
		Button.__del__(self)

		self.eventUp = None
		self.eventDown = None

	def SetToggleUpEvent(self, event):
		self.eventUp = event

	def SetToggleDownEvent(self, event):
		self.eventDown = event

	def RegisterWindow(self, layer):
		self.hWnd = wndMgr.RegisterToggleButton(self, layer)

	def OnToggleUp(self):
		if self.eventUp:
			self.eventUp()

	def OnToggleDown(self):
		if self.eventDown:
			self.eventDown()

class DragButton(Button):
	def __init__(self):
		Button.__init__(self)
		self.AddFlag("movable")

		self.callbackEnable = True
		self.eventMove = lambda: None

	def __del__(self):
		Button.__del__(self)

		self.eventMove = lambda: None

	def RegisterWindow(self, layer):
		self.hWnd = wndMgr.RegisterDragButton(self, layer)

	def SetMoveEvent(self, event):
		self.eventMove = event

	def SetRestrictMovementArea(self, x, y, width, height):
		wndMgr.SetRestrictMovementArea(self.hWnd, x, y, width, height)

	def TurnOnCallBack(self):
		self.callbackEnable = True

	def TurnOffCallBack(self):
		self.callbackEnable = False

	def OnMove(self):
		if self.callbackEnable:
			self.eventMove()

class NumberLine(Window):

	def __init__(self, layer = "UI"):
		Window.__init__(self, layer)

	def __del__(self):
		Window.__del__(self)

	def RegisterWindow(self, layer):
		self.hWnd = wndMgr.RegisterNumberLine(self, layer)

	def SetHorizontalAlignCenter(self):
		wndMgr.SetNumberHorizontalAlignCenter(self.hWnd)

	def SetHorizontalAlignRight(self):
		wndMgr.SetNumberHorizontalAlignRight(self.hWnd)

	def SetPath(self, path):
		wndMgr.SetPath(self.hWnd, path)

	def SetNumber(self, number):
		wndMgr.SetNumber(self.hWnd, number)

###################################################################################################
## PythonScript Element
###################################################################################################

class Box(Window):

	def RegisterWindow(self, layer):
		self.hWnd = wndMgr.RegisterBox(self, layer)

	def SetColor(self, color):
		wndMgr.SetColor(self.hWnd, color)

class Bar(Window):

	def RegisterWindow(self, layer):
		self.hWnd = wndMgr.RegisterBar(self, layer)

	def SetColor(self, color):
		wndMgr.SetColor(self.hWnd, color)

class Line(Window):

	def RegisterWindow(self, layer):
		self.hWnd = wndMgr.RegisterLine(self, layer)

	def SetColor(self, color):
		wndMgr.SetColor(self.hWnd, color)

class SlotBar(Window):

	def __init__(self):
		Window.__init__(self)
		wndMgr.SetColor(self.hWnd, SLOT3D_DARK_COLOR, SLOT3D_LIGHT_COLOR, SLOT3D_FILL_COLOR)

	def RegisterWindow(self, layer):
		self.hWnd = wndMgr.RegisterBar3D(self, layer)

## Same with SlotBar
class Bar3D(Window):

	def __init__(self):
		Window.__init__(self)
		wndMgr.SetColor(self.hWnd, SLOT3D_DARK_COLOR, SLOT3D_LIGHT_COLOR, SLOT3D_FILL_COLOR)

	def RegisterWindow(self, layer):
		self.hWnd = wndMgr.RegisterBar3D(self, layer)

	def SetColor(self, left, right, center):
		wndMgr.SetColor(self.hWnd, left, right, center)

class SlotWindow(Window):

	def __init__(self):
		Window.__init__(self)

		self.StartIndex = 0

		self.eventSelectEmptySlot = None
		self.eventSelectItemSlot = None
		self.eventUnselectEmptySlot = None
		self.eventUnselectItemSlot = None
		self.eventUseSlot = None
		self.eventOverInItem = None
		self.eventOverOutItem = None
		self.eventPressedSlotButton = None

	def __del__(self):
		Window.__del__(self)

		self.eventSelectEmptySlot = None
		self.eventSelectItemSlot = None
		self.eventUnselectEmptySlot = None
		self.eventUnselectItemSlot = None
		self.eventUseSlot = None
		self.eventOverInItem = None
		self.eventOverOutItem = None
		self.eventPressedSlotButton = None

	def RegisterWindow(self, layer):
		self.hWnd = wndMgr.RegisterSlotWindow(self, layer)

	def SetSlotStyle(self, style):
		wndMgr.SetSlotStyle(self.hWnd, style)

	def HasSlot(self, slotIndex):
		return wndMgr.HasSlot(self.hWnd, slotIndex)

	def SetSlotBaseImage(self, imageFileName, r, g, b, a):
		wndMgr.SetSlotBaseImage(self.hWnd, imageFileName, r, g, b, a)

	def SetCoverButton(self,\
						slotIndex,\
						upName="d:/ymir work/ui/public/slot_cover_button_01.sub",\
						overName="d:/ymir work/ui/public/slot_cover_button_02.sub",\
						downName="d:/ymir work/ui/public/slot_cover_button_03.sub",\
						disableName="d:/ymir work/ui/public/slot_cover_button_04.sub",\
						LeftButtonEnable = False,\
						RightButtonEnable = True):
		wndMgr.SetCoverButton(self.hWnd, slotIndex, upName, overName, downName, disableName, LeftButtonEnable, RightButtonEnable)

	def EnableCoverButton(self, slotIndex):
		wndMgr.EnableCoverButton(self.hWnd, slotIndex)

	def DisableCoverButton(self, slotIndex):
		wndMgr.DisableCoverButton(self.hWnd, slotIndex)
		
	def SetAlwaysRenderCoverButton(self, slotIndex, bAlwaysRender = True):
		wndMgr.SetAlwaysRenderCoverButton(self.hWnd, slotIndex, bAlwaysRender)

	def AppendSlotButton(self, upName, overName, downName):
		wndMgr.AppendSlotButton(self.hWnd, upName, overName, downName)

	def ShowSlotButton(self, slotNumber):
		wndMgr.ShowSlotButton(self.hWnd, slotNumber)

	def HideAllSlotButton(self):
		wndMgr.HideAllSlotButton(self.hWnd)

	def AppendRequirementSignImage(self, filename):
		wndMgr.AppendRequirementSignImage(self.hWnd, filename)

	def ShowRequirementSign(self, slotNumber):
		wndMgr.ShowRequirementSign(self.hWnd, slotNumber)

	def HideRequirementSign(self, slotNumber):
		wndMgr.HideRequirementSign(self.hWnd, slotNumber)

	def ActivateSlot(self, slotNumber):
		wndMgr.ActivateSlot(self.hWnd, slotNumber)

	def DeactivateSlot(self, slotNumber):
		wndMgr.DeactivateSlot(self.hWnd, slotNumber)

	def ShowSlotBaseImage(self, slotNumber):
		wndMgr.ShowSlotBaseImage(self.hWnd, slotNumber)

	def HideSlotBaseImage(self, slotNumber):
		wndMgr.HideSlotBaseImage(self.hWnd, slotNumber)

	def SAFE_SetButtonEvent(self, button, state, event):
		if "LEFT"==button:
			if "EMPTY"==state:
				self.eventSelectEmptySlot=__mem_func__(event)
			elif "EXIST"==state:
				self.eventSelectItemSlot=__mem_func__(event)
			elif "ALWAYS"==state:
				self.eventSelectEmptySlot=__mem_func__(event)
				self.eventSelectItemSlot=__mem_func__(event)
		elif "RIGHT"==button:
			if "EMPTY"==state:
				self.eventUnselectEmptySlot=__mem_func__(event)
			elif "EXIST"==state:
				self.eventUnselectItemSlot=__mem_func__(event)
			elif "ALWAYS"==state:
				self.eventUnselectEmptySlot=__mem_func__(event)
				self.eventUnselectItemSlot=__mem_func__(event)

	def SetSelectEmptySlotEvent(self, empty):
		self.eventSelectEmptySlot = empty

	def SetSelectItemSlotEvent(self, item):
		self.eventSelectItemSlot = item

	def SetUnselectEmptySlotEvent(self, empty):
		self.eventUnselectEmptySlot = empty

	def SetUnselectItemSlotEvent(self, item):
		self.eventUnselectItemSlot = item

	def SetUseSlotEvent(self, use):
		self.eventUseSlot = use

	def SetOverInItemEvent(self, event):
		self.eventOverInItem = event

	def SetOverOutItemEvent(self, event):
		self.eventOverOutItem = event

	def SetPressedSlotButtonEvent(self, event):
		self.eventPressedSlotButton = event

	def GetSlotCount(self):
		return wndMgr.GetSlotCount(self.hWnd)

	def SetUseMode(self, flag):
		"True�϶��� ItemToItem �� �������� �����ش�"
		wndMgr.SetUseMode(self.hWnd, flag)

	def SetUsableItem(self, flag): 
		"True�� ���� ����Ų �������� ItemToItem ���� �����ϴ�"
		wndMgr.SetUsableItem(self.hWnd, flag)

	## Slot
	def SetSlotCoolTime(self, slotIndex, coolTime, elapsedTime = 0.0):
		wndMgr.SetSlotCoolTime(self.hWnd, slotIndex, coolTime, elapsedTime)

	def StoreSlotCoolTime(self, key, slotIndex, coolTime, elapsedTime = 0.0):
		wndMgr.StoreSlotCoolTime(self.hWnd, key, slotIndex, coolTime, elapsedTime)

	def RestoreSlotCoolTime(self, key):
		wndMgr.RestoreSlotCoolTime(self.hWnd, key)

	def TransferSlotCoolTime(self, slotIndex1, slotIndex2):
		wndMgr.TransferSlotCoolTime(self.hWnd, slotIndex1, slotIndex2)

	def DisableSlot(self, slotIndex):
		wndMgr.DisableSlot(self.hWnd, slotIndex)

	def EnableSlot(self, slotIndex):
		wndMgr.EnableSlot(self.hWnd, slotIndex)

	def LockSlot(self, slotIndex):
		wndMgr.LockSlot(self.hWnd, slotIndex)

	def UnlockSlot(self, slotIndex):
		wndMgr.UnlockSlot(self.hWnd, slotIndex)

	def RefreshSlot(self):
		wndMgr.RefreshSlot(self.hWnd)

	def ClearSlot(self, slotNumber):
		wndMgr.ClearSlot(self.hWnd, slotNumber)

	def ClearAllSlot(self):
		wndMgr.ClearAllSlot(self.hWnd)

	def AppendSlot(self, index, x, y, width, height):
		wndMgr.AppendSlot(self.hWnd, index, x, y, width, height)

	def SetSlot(self, slotIndex, itemIndex, width, height, icon, diffuseColor = (1.0, 1.0, 1.0, 1.0)):
		wndMgr.SetSlot(self.hWnd, slotIndex, itemIndex, width, height, icon, diffuseColor)

	def SetSlotCount(self, slotNumber, count):
		wndMgr.SetSlotCount(self.hWnd, slotNumber, count)

	def SetSlotCountNew(self, slotNumber, grade, count):
		wndMgr.SetSlotCountNew(self.hWnd, slotNumber, grade, count)

	def SetItemSlot(self, renderingSlotNumber, ItemIndex, ItemCount = 0, diffuseColor = (1.0, 1.0, 1.0, 1.0)):
		if 0 == ItemIndex or None == ItemIndex:
			wndMgr.ClearSlot(self.hWnd, renderingSlotNumber)
			return

		item.SelectItem(ItemIndex)
		itemIcon = item.GetIconImage()

		item.SelectItem(ItemIndex)
		(width, height) = item.GetItemSize()
		
		wndMgr.SetSlot(self.hWnd, renderingSlotNumber, ItemIndex, width, height, itemIcon, diffuseColor)
		wndMgr.SetSlotCount(self.hWnd, renderingSlotNumber, ItemCount)

	def SetSkillSlot(self, renderingSlotNumber, skillIndex, skillLevel):

		skillIcon = skill.GetIconImage(skillIndex)

		if 0 == skillIcon:
			wndMgr.ClearSlot(self.hWnd, renderingSlotNumber)
			return

		wndMgr.SetSlot(self.hWnd, renderingSlotNumber, skillIndex, 1, 1, skillIcon)
		wndMgr.SetSlotCount(self.hWnd, renderingSlotNumber, skillLevel)

	def SetSkillSlotNew(self, renderingSlotNumber, skillIndex, skillGrade, skillLevel):
		
		skillIcon = skill.GetIconImageNew(skillIndex, skillGrade)

		if 0 == skillIcon:
			wndMgr.ClearSlot(self.hWnd, renderingSlotNumber)
			return

		wndMgr.SetSlot(self.hWnd, renderingSlotNumber, skillIndex, 1, 1, skillIcon)

	def SetEmotionSlot(self, renderingSlotNumber, emotionIndex):
		import player
		icon = player.GetEmotionIconImage(emotionIndex)

		if 0 == icon:
			wndMgr.ClearSlot(self.hWnd, renderingSlotNumber)
			return

		wndMgr.SetSlot(self.hWnd, renderingSlotNumber, emotionIndex, 1, 1, icon)

	def SetRenderSlot(self, renderingSlotNumber, diffuseColor = (1.0, 1.0, 1.0, 1.0)):
		wndMgr.SetSlot(self.hWnd, renderingSlotNumber, 1, 1, 1, 0, diffuseColor)
		wndMgr.SetSlotCount(self.hWnd, renderingSlotNumber, 0)

	## Event
	def OnSelectEmptySlot(self, slotNumber):
		if self.eventSelectEmptySlot:
			self.eventSelectEmptySlot(slotNumber)

	def OnSelectItemSlot(self, slotNumber):
		if self.eventSelectItemSlot:
			self.eventSelectItemSlot(slotNumber)

	def OnUnselectEmptySlot(self, slotNumber):
		if self.eventUnselectEmptySlot:
			self.eventUnselectEmptySlot(slotNumber)

	def OnUnselectItemSlot(self, slotNumber):
		if self.eventUnselectItemSlot:
			self.eventUnselectItemSlot(slotNumber)

	def OnUseSlot(self, slotNumber):
		if self.eventUseSlot:
			self.eventUseSlot(slotNumber)

	def OnOverInItem(self, slotNumber):
		if self.eventOverInItem:
			self.eventOverInItem(slotNumber)

	def OnOverOutItem(self):
		if self.eventOverOutItem:
			self.eventOverOutItem()

	def OnPressedSlotButton(self, slotNumber):
		if self.eventPressedSlotButton:
			self.eventPressedSlotButton(slotNumber)

	def GetStartIndex(self):
		return 0

class GridSlotWindow(SlotWindow):

	def __init__(self):
		SlotWindow.__init__(self)

		self.startIndex = 0

	def __del__(self):
		SlotWindow.__del__(self)

	def RegisterWindow(self, layer):
		self.hWnd = wndMgr.RegisterGridSlotWindow(self, layer)

	def ArrangeSlot(self, StartIndex, xCount, yCount, xSize, ySize, xBlank, yBlank):

		self.startIndex = StartIndex

		wndMgr.ArrangeSlot(self.hWnd, StartIndex, xCount, yCount, xSize, ySize, xBlank, yBlank)
		self.startIndex = StartIndex

	def GetStartIndex(self):
		return self.startIndex

class TitleBar(Window):

	BLOCK_WIDTH = 32
	BLOCK_HEIGHT = 23

	def __init__(self):
		Window.__init__(self)
		self.AddFlag("attach")

	def __del__(self):
		Window.__del__(self)

	def MakeTitleBar(self, width, color):

		## ���� Color�� ����ϰ� ���� ����

		width = max(64, width)

		imgLeft = ImageBox()
		imgCenter = ExpandedImageBox()
		imgRight = ImageBox()
		imgLeft.AddFlag("not_pick")
		imgCenter.AddFlag("not_pick")
		imgRight.AddFlag("not_pick")
		imgLeft.SetParent(self)
		imgCenter.SetParent(self)
		imgRight.SetParent(self)

		if app.IsRTL():
			imgLeft.LoadImage("locale/ae/ui/pattern/titlebar_left.tga")
			imgCenter.LoadImage("locale/ae/ui/pattern/titlebar_center.tga")
			imgRight.LoadImage("locale/ae/ui/pattern/titlebar_right.tga")
		else:
			imgLeft.LoadImage("d:/ymir work/ui/pattern/titlebar_left.tga")
			imgCenter.LoadImage("d:/ymir work/ui/pattern/titlebar_center.tga")
			imgRight.LoadImage("d:/ymir work/ui/pattern/titlebar_right.tga")

		imgLeft.Show()
		imgCenter.Show()
		imgRight.Show()

		btnClose = Button()
		btnClose.SetParent(self)
		btnClose.SetUpVisual("d:/ymir work/ui/public/close_button_01.sub")
		btnClose.SetOverVisual("d:/ymir work/ui/public/close_button_02.sub")
		btnClose.SetDownVisual("d:/ymir work/ui/public/close_button_03.sub")
		btnClose.SetToolTipText(localeInfo.UI_CLOSE, 0, -23)
		btnClose.Show()

		self.imgLeft = imgLeft
		self.imgCenter = imgCenter
		self.imgRight = imgRight
		self.btnClose = btnClose

		self.SetWidth(width)

	def SetWidth(self, width):
		self.imgCenter.SetRenderingRect(0.0, 0.0, float((width - self.BLOCK_WIDTH*2) - self.BLOCK_WIDTH) / self.BLOCK_WIDTH, 0.0)
		self.imgCenter.SetPosition(self.BLOCK_WIDTH, 0)
		self.imgRight.SetPosition(width - self.BLOCK_WIDTH, 0)

		if app.IsRTL():
			self.btnClose.SetPosition(3, 3)
		else:
			self.btnClose.SetPosition(width - self.btnClose.GetWidth() - 3, 3)

		self.SetSize(width, self.BLOCK_HEIGHT)

		title = getattr(self, "sw2TitleText", None) # [C-DESIGN-j] Titel aus dem Layout: Breite neu pruefen
		if title:
			FitTitleFont(title, width - TITLE_CLOSE_SPACE, self)

	def SetCloseEvent(self, event):
		self.btnClose.SetEvent(event)

class HorizontalBar(Window):

	BLOCK_WIDTH = 32
	BLOCK_HEIGHT = 17

	def __init__(self):
		Window.__init__(self)
		self.AddFlag("attach")

	def __del__(self):
		Window.__del__(self)

	def Create(self, width):

		width = max(96, width)

		imgLeft = ImageBox()
		imgLeft.SetParent(self)
		imgLeft.AddFlag("not_pick")
		imgLeft.LoadImage("d:/ymir work/ui/pattern/horizontalbar_left.tga")
		imgLeft.Show()

		imgCenter = ExpandedImageBox()
		imgCenter.SetParent(self)
		imgCenter.AddFlag("not_pick")
		imgCenter.LoadImage("d:/ymir work/ui/pattern/horizontalbar_center.tga")
		imgCenter.Show()

		imgRight = ImageBox()
		imgRight.SetParent(self)
		imgRight.AddFlag("not_pick")
		imgRight.LoadImage("d:/ymir work/ui/pattern/horizontalbar_right.tga")
		imgRight.Show()

		self.imgLeft = imgLeft
		self.imgCenter = imgCenter
		self.imgRight = imgRight
		self.SetWidth(width)

	def SetWidth(self, width):
		self.imgCenter.SetRenderingRect(0.0, 0.0, float((width - self.BLOCK_WIDTH*2) - self.BLOCK_WIDTH) / self.BLOCK_WIDTH, 0.0)
		self.imgCenter.SetPosition(self.BLOCK_WIDTH, 0)
		self.imgRight.SetPosition(width - self.BLOCK_WIDTH, 0)
		self.SetSize(width, self.BLOCK_HEIGHT)

class Gauge(Window):

	SLOT_WIDTH = 16
	SLOT_HEIGHT = 7

	GAUGE_TEMPORARY_PLACE = 12
	GAUGE_WIDTH = 16

	def __init__(self):
		Window.__init__(self)
		self.width = 0
	def __del__(self):
		Window.__del__(self)

	def MakeGauge(self, width, color):

		self.width = max(48, width)

		imgSlotLeft = ImageBox()
		imgSlotLeft.SetParent(self)
		imgSlotLeft.LoadImage("d:/ymir work/ui/pattern/gauge_slot_left.tga")
		imgSlotLeft.Show()

		imgSlotRight = ImageBox()
		imgSlotRight.SetParent(self)
		imgSlotRight.LoadImage("d:/ymir work/ui/pattern/gauge_slot_right.tga")
		imgSlotRight.Show()
		imgSlotRight.SetPosition(width - self.SLOT_WIDTH, 0)

		imgSlotCenter = ExpandedImageBox()
		imgSlotCenter.SetParent(self)
		imgSlotCenter.LoadImage("d:/ymir work/ui/pattern/gauge_slot_center.tga")
		imgSlotCenter.Show()
		imgSlotCenter.SetRenderingRect(0.0, 0.0, float((width - self.SLOT_WIDTH*2) - self.SLOT_WIDTH) / self.SLOT_WIDTH, 0.0)
		imgSlotCenter.SetPosition(self.SLOT_WIDTH, 0)

		imgGauge = ExpandedImageBox()
		imgGauge.SetParent(self)
		imgGauge.LoadImage("d:/ymir work/ui/pattern/gauge_" + color + ".tga")
		imgGauge.Show()
		imgGauge.SetRenderingRect(0.0, 0.0, 0.0, 0.0)
		imgGauge.SetPosition(self.GAUGE_TEMPORARY_PLACE, 0)

		imgSlotLeft.AddFlag("attach")
		imgSlotCenter.AddFlag("attach")
		imgSlotRight.AddFlag("attach")

		self.imgLeft = imgSlotLeft
		self.imgCenter = imgSlotCenter
		self.imgRight = imgSlotRight
		self.imgGauge = imgGauge

		self.SetSize(width, self.SLOT_HEIGHT)

	def SetPercentage(self, curValue, maxValue):

		# PERCENTAGE_MAX_VALUE_ZERO_DIVISION_ERROR
		if maxValue > 0.0:
			percentage = min(1.0, float(curValue)/float(maxValue))
		else:
			percentage = 0.0
		# END_OF_PERCENTAGE_MAX_VALUE_ZERO_DIVISION_ERROR

		gaugeSize = -1.0 + float(self.width - self.GAUGE_TEMPORARY_PLACE*2) * percentage / self.GAUGE_WIDTH
		self.imgGauge.SetRenderingRect(0.0, 0.0, gaugeSize, 0.0)

class Board(Window):

	CORNER_WIDTH = 32
	CORNER_HEIGHT = 32
	LINE_WIDTH = 128
	LINE_HEIGHT = 128

	LT = 0
	LB = 1
	RT = 2
	RB = 3
	L = 0
	R = 1
	T = 2
	B = 3

	def __init__(self):
		Window.__init__(self)

		self.MakeBoard("d:/ymir work/ui/pattern/Board_Corner_", "d:/ymir work/ui/pattern/Board_Line_")
		self.MakeBase()

	def MakeBoard(self, cornerPath, linePath):

		CornerFileNames = [ cornerPath+dir+".tga" for dir in ("LeftTop", "LeftBottom", "RightTop", "RightBottom", ) ]
		LineFileNames = [ linePath+dir+".tga" for dir in ("Left", "Right", "Top", "Bottom", ) ]
		"""
		CornerFileNames = (
							"d:/ymir work/ui/pattern/Board_Corner_LeftTop.tga",
							"d:/ymir work/ui/pattern/Board_Corner_LeftBottom.tga",
							"d:/ymir work/ui/pattern/Board_Corner_RightTop.tga",
							"d:/ymir work/ui/pattern/Board_Corner_RightBottom.tga",
							)
		LineFileNames = (
							"d:/ymir work/ui/pattern/Board_Line_Left.tga",
							"d:/ymir work/ui/pattern/Board_Line_Right.tga",
							"d:/ymir work/ui/pattern/Board_Line_Top.tga",
							"d:/ymir work/ui/pattern/Board_Line_Bottom.tga",
							)
		"""

		self.Corners = []
		for fileName in CornerFileNames:
			Corner = ExpandedImageBox()
			Corner.AddFlag("not_pick")
			Corner.LoadImage(fileName)
			Corner.SetParent(self)
			Corner.SetPosition(0, 0)
			Corner.Show()
			self.Corners.append(Corner)

		self.Lines = []
		for fileName in LineFileNames:
			Line = ExpandedImageBox()
			Line.AddFlag("not_pick")
			Line.LoadImage(fileName)
			Line.SetParent(self)
			Line.SetPosition(0, 0)
			Line.Show()
			self.Lines.append(Line)

		self.Lines[self.L].SetPosition(0, self.CORNER_HEIGHT)
		self.Lines[self.T].SetPosition(self.CORNER_WIDTH, 0)

	def MakeBase(self):
		self.Base = ExpandedImageBox()
		self.Base.AddFlag("not_pick")
		self.Base.LoadImage("d:/ymir work/ui/pattern/Board_Base.tga")
		self.Base.SetParent(self)
		self.Base.SetPosition(self.CORNER_WIDTH, self.CORNER_HEIGHT)
		self.Base.Show()

	def __del__(self):
		Window.__del__(self)

	def SetSize(self, width, height):

		width = max(self.CORNER_WIDTH*2, width)
		height = max(self.CORNER_HEIGHT*2, height)
		Window.SetSize(self, width, height)

		self.Corners[self.LB].SetPosition(0, height - self.CORNER_HEIGHT)
		self.Corners[self.RT].SetPosition(width - self.CORNER_WIDTH, 0)
		self.Corners[self.RB].SetPosition(width - self.CORNER_WIDTH, height - self.CORNER_HEIGHT)
		self.Lines[self.R].SetPosition(width - self.CORNER_WIDTH, self.CORNER_HEIGHT)
		self.Lines[self.B].SetPosition(self.CORNER_HEIGHT, height - self.CORNER_HEIGHT)

		verticalShowingPercentage = float((height - self.CORNER_HEIGHT*2) - self.LINE_HEIGHT) / self.LINE_HEIGHT
		horizontalShowingPercentage = float((width - self.CORNER_WIDTH*2) - self.LINE_WIDTH) / self.LINE_WIDTH
		self.Lines[self.L].SetRenderingRect(0, 0, 0, verticalShowingPercentage)
		self.Lines[self.R].SetRenderingRect(0, 0, 0, verticalShowingPercentage)
		self.Lines[self.T].SetRenderingRect(0, 0, horizontalShowingPercentage, 0)
		self.Lines[self.B].SetRenderingRect(0, 0, horizontalShowingPercentage, 0)

		if self.Base:
			self.Base.SetRenderingRect(0, 0, horizontalShowingPercentage, verticalShowingPercentage)

class BoardWithTitleBar(Board):
	def __init__(self):
		Board.__init__(self)

		titleBar = TitleBar()
		titleBar.SetParent(self)
		titleBar.MakeTitleBar(0, "red")
		titleBar.SetPosition(8, 7)
		titleBar.Show()

		titleName = TextLine()
		titleName.SetParent(titleBar)
		titleName.SetFontName(GetTitleFontName()) # [C-DESIGN-f]
		titleName.sw2TitleFont = GetTitleFontName() # [C-DESIGN-j]
		titleName.SetFontColor(*TITLE_TEXT_RGB)
		titleName.SetPosition(0, 4)
		titleName.SetWindowHorizontalAlignCenter()
		titleName.SetHorizontalAlignCenter()
		titleName.Show()

		self.titleBar = titleBar
		self.titleName = titleName

		self.SetCloseEvent(self.Hide)

	def __del__(self):
		Board.__del__(self)
		self.titleBar = None
		self.titleName = None

	def SetSize(self, width, height):
		self.titleBar.SetWidth(width - 15)
		#self.pickRestrictWindow.SetSize(width, height - 30)
		Board.SetSize(self, width, height)
		if getattr(self, "titleText", None): # [C-DESIGN-f] Breite geaendert -> Titelschrift neu pruefen
			self.SetTitleName(self.titleText)
		self.titleName.UpdateRect()

	def SetTitleColor(self, color):
		self.titleName.SetPackedFontColor(color)

	def SetTitleName(self, name):
		titleFont = GetTitleFontName() # [C-DESIGN-f]
		if getattr(self.titleName, "fontName", None) != titleFont:
			self.titleName.SetFontName(titleFont)
			self.titleName.SetText("")
		self.titleName.sw2TitleFont = titleFont # [C-DESIGN-j]
		self.titleText = name
		self.titleName.SetText(name)
		FitTitleFont(self.titleName, self.titleBar.GetWidth() - TITLE_CLOSE_SPACE, self.titleBar)

	def GetTitleShortfall(self):
		# [C-DESIGN-j] Pixel, die dem Titel in der Titelschrift neben dem Schliessen-Knopf fehlen (gerade Zahl, 0 = passt)
		# - fuer einfache Dialoge, die dann breiter werden (uicommon.InputDialog, uipickmoney)
		text = getattr(self, "titleText", None)
		if not text:
			return 0
		need = _LayoutMeasure().TitleWidth(text) - (self.titleBar.GetWidth() - TITLE_CLOSE_SPACE)
		if need <= 0:
			return 0
		return need + (need & 1)

	def SetCloseEvent(self, event):
		self.titleBar.SetCloseEvent(event)

class ThinBoard(Window):

	CORNER_WIDTH = 16
	CORNER_HEIGHT = 16
	LINE_WIDTH = 16
	LINE_HEIGHT = 16
	BOARD_COLOR = grp.GenerateColor(0.0435, 0.0395, 0.0355, 0.86) # [C-DESIGN-b] --ink 86 % = Flaeche in pattern/thinboard_*.tga (11,10,9,219)

	LT = 0
	LB = 1
	RT = 2
	RB = 3
	L = 0
	R = 1
	T = 2
	B = 3

	def __init__(self, layer = "UI"):
		Window.__init__(self, layer)

		CornerFileNames = [ "d:/ymir work/ui/pattern/ThinBoard_Corner_"+dir+".tga" for dir in ["LeftTop","LeftBottom","RightTop","RightBottom"] ]
		LineFileNames = [ "d:/ymir work/ui/pattern/ThinBoard_Line_"+dir+".tga" for dir in ["Left","Right","Top","Bottom"] ]

		self.Corners = []
		for fileName in CornerFileNames:
			Corner = ExpandedImageBox()
			Corner.AddFlag("attach")
			Corner.AddFlag("not_pick")
			Corner.LoadImage(fileName)
			Corner.SetParent(self)
			Corner.SetPosition(0, 0)
			Corner.Show()
			self.Corners.append(Corner)

		self.Lines = []
		for fileName in LineFileNames:
			Line = ExpandedImageBox()
			Line.AddFlag("attach")
			Line.AddFlag("not_pick")
			Line.LoadImage(fileName)
			Line.SetParent(self)
			Line.SetPosition(0, 0)
			Line.Show()
			self.Lines.append(Line)

		Base = Bar()
		Base.SetParent(self)
		Base.AddFlag("attach")
		Base.AddFlag("not_pick")
		Base.SetPosition(self.CORNER_WIDTH, self.CORNER_HEIGHT)
		Base.SetColor(self.BOARD_COLOR)
		Base.Show()
		self.Base = Base

		self.Lines[self.L].SetPosition(0, self.CORNER_HEIGHT)
		self.Lines[self.T].SetPosition(self.CORNER_WIDTH, 0)

	def __del__(self):
		Window.__del__(self)

	def SetSize(self, width, height):

		width = max(self.CORNER_WIDTH*2, width)
		height = max(self.CORNER_HEIGHT*2, height)
		Window.SetSize(self, width, height)

		self.Corners[self.LB].SetPosition(0, height - self.CORNER_HEIGHT)
		self.Corners[self.RT].SetPosition(width - self.CORNER_WIDTH, 0)
		self.Corners[self.RB].SetPosition(width - self.CORNER_WIDTH, height - self.CORNER_HEIGHT)
		self.Lines[self.R].SetPosition(width - self.CORNER_WIDTH, self.CORNER_HEIGHT)
		self.Lines[self.B].SetPosition(self.CORNER_HEIGHT, height - self.CORNER_HEIGHT)

		verticalShowingPercentage = float((height - self.CORNER_HEIGHT*2) - self.LINE_HEIGHT) / self.LINE_HEIGHT
		horizontalShowingPercentage = float((width - self.CORNER_WIDTH*2) - self.LINE_WIDTH) / self.LINE_WIDTH
		self.Lines[self.L].SetRenderingRect(0, 0, 0, verticalShowingPercentage)
		self.Lines[self.R].SetRenderingRect(0, 0, 0, verticalShowingPercentage)
		self.Lines[self.T].SetRenderingRect(0, 0, horizontalShowingPercentage, 0)
		self.Lines[self.B].SetRenderingRect(0, 0, horizontalShowingPercentage, 0)
		self.Base.SetSize(width - self.CORNER_WIDTH*2, height - self.CORNER_HEIGHT*2)

	def ShowInternal(self):
		self.Base.Show()
		for wnd in self.Lines:
			wnd.Show()
		for wnd in self.Corners:
			wnd.Show()

	def HideInternal(self):
		self.Base.Hide()
		for wnd in self.Lines:
			wnd.Hide()
		for wnd in self.Corners:
			wnd.Hide()

class ScrollBar(Window):

	SCROLLBAR_WIDTH = 17
	SCROLLBAR_MIDDLE_HEIGHT = 9
	SCROLLBAR_BUTTON_WIDTH = 17
	SCROLLBAR_BUTTON_HEIGHT = 17
	MIDDLE_BAR_POS = 5
	MIDDLE_BAR_UPPER_PLACE = 3
	MIDDLE_BAR_DOWNER_PLACE = 4
	TEMP_SPACE = MIDDLE_BAR_UPPER_PLACE + MIDDLE_BAR_DOWNER_PLACE

	class MiddleBar(DragButton):
		def __init__(self):
			DragButton.__init__(self)
			self.AddFlag("movable")
			#self.AddFlag("restrict_x")

		def MakeImage(self):
			top = ImageBox()
			top.SetParent(self)
			top.LoadImage("d:/ymir work/ui/pattern/ScrollBar_Top.tga")
			top.SetPosition(0, 0)
			top.AddFlag("not_pick")
			top.Show()
			bottom = ImageBox()
			bottom.SetParent(self)
			bottom.LoadImage("d:/ymir work/ui/pattern/ScrollBar_Bottom.tga")
			bottom.AddFlag("not_pick")
			bottom.Show()

			middle = ExpandedImageBox()
			middle.SetParent(self)
			middle.LoadImage("d:/ymir work/ui/pattern/ScrollBar_Middle.tga")
			middle.SetPosition(0, 4)
			middle.AddFlag("not_pick")
			middle.Show()

			self.top = top
			self.bottom = bottom
			self.middle = middle

		def SetSize(self, height):
			height = max(12, height)
			DragButton.SetSize(self, 10, height)
			self.bottom.SetPosition(0, height-4)

			height -= 4*3
			self.middle.SetRenderingRect(0, 0, 0, float(height)/4.0)

	def __init__(self):
		Window.__init__(self)

		self.pageSize = 1
		self.curPos = 0.0
		self.eventScroll = lambda *arg: None
		self.lockFlag = False
		self.scrollStep = 0.20


		self.CreateScrollBar()

	def __del__(self):
		Window.__del__(self)

	def CreateScrollBar(self):
		barSlot = Bar3D()
		barSlot.SetParent(self)
		barSlot.AddFlag("not_pick")
		barSlot.Show()

		middleBar = self.MiddleBar()
		middleBar.SetParent(self)
		middleBar.SetMoveEvent(__mem_func__(self.OnMove))
		middleBar.Show()
		middleBar.MakeImage()
		middleBar.SetSize(12)

		upButton = Button()
		upButton.SetParent(self)
		upButton.SetEvent(__mem_func__(self.OnUp))
		upButton.SetUpVisual("d:/ymir work/ui/public/scrollbar_up_button_01.sub")
		upButton.SetOverVisual("d:/ymir work/ui/public/scrollbar_up_button_02.sub")
		upButton.SetDownVisual("d:/ymir work/ui/public/scrollbar_up_button_03.sub")
		upButton.Show()

		downButton = Button()
		downButton.SetParent(self)
		downButton.SetEvent(__mem_func__(self.OnDown))
		downButton.SetUpVisual("d:/ymir work/ui/public/scrollbar_down_button_01.sub")
		downButton.SetOverVisual("d:/ymir work/ui/public/scrollbar_down_button_02.sub")
		downButton.SetDownVisual("d:/ymir work/ui/public/scrollbar_down_button_03.sub")
		downButton.Show()

		self.upButton = upButton
		self.downButton = downButton
		self.middleBar = middleBar
		self.barSlot = barSlot

		self.SCROLLBAR_WIDTH = self.upButton.GetWidth()
		self.SCROLLBAR_MIDDLE_HEIGHT = self.middleBar.GetHeight()
		self.SCROLLBAR_BUTTON_WIDTH = self.upButton.GetWidth()
		self.SCROLLBAR_BUTTON_HEIGHT = self.upButton.GetHeight()

	def Destroy(self):
		self.middleBar = None
		self.upButton = None
		self.downButton = None
		self.eventScroll = lambda *arg: None

	def SetScrollEvent(self, event):
		self.eventScroll = event

	def SetMiddleBarSize(self, pageScale):
		realHeight = self.GetHeight() - self.SCROLLBAR_BUTTON_HEIGHT*2
		self.SCROLLBAR_MIDDLE_HEIGHT = int(pageScale * float(realHeight))
		self.middleBar.SetSize(self.SCROLLBAR_MIDDLE_HEIGHT)
		self.pageSize = (self.GetHeight() - self.SCROLLBAR_BUTTON_HEIGHT*2) - self.SCROLLBAR_MIDDLE_HEIGHT - (self.TEMP_SPACE)

	def SetScrollBarSize(self, height):
		self.pageSize = (height - self.SCROLLBAR_BUTTON_HEIGHT*2) - self.SCROLLBAR_MIDDLE_HEIGHT - (self.TEMP_SPACE)
		self.SetSize(self.SCROLLBAR_WIDTH, height)
		self.upButton.SetPosition(0, 0)
		self.downButton.SetPosition(0, height - self.SCROLLBAR_BUTTON_HEIGHT)
		self.middleBar.SetRestrictMovementArea(self.MIDDLE_BAR_POS, self.SCROLLBAR_BUTTON_HEIGHT + self.MIDDLE_BAR_UPPER_PLACE, self.MIDDLE_BAR_POS+2, height - self.SCROLLBAR_BUTTON_HEIGHT*2 - self.TEMP_SPACE)
		self.middleBar.SetPosition(self.MIDDLE_BAR_POS, 0)

		self.UpdateBarSlot()

	def UpdateBarSlot(self):
		self.barSlot.SetPosition(0, self.SCROLLBAR_BUTTON_HEIGHT)
		self.barSlot.SetSize(self.GetWidth() - 2, self.GetHeight() - self.SCROLLBAR_BUTTON_HEIGHT*2 - 2)

	def GetPos(self):
		return self.curPos

	def SetPos(self, pos):
		pos = max(0.0, pos)
		pos = min(1.0, pos)

		newPos = float(self.pageSize) * pos
		self.middleBar.SetPosition(self.MIDDLE_BAR_POS, int(newPos) + self.SCROLLBAR_BUTTON_HEIGHT + self.MIDDLE_BAR_UPPER_PLACE)
		self.OnMove()

	def SetScrollStep(self, step):
		self.scrollStep = step
	
	def GetScrollStep(self):
		return self.scrollStep
		
	def OnUp(self):
		self.SetPos(self.curPos-self.scrollStep)

	def OnDown(self):
		self.SetPos(self.curPos+self.scrollStep)

	def OnMove(self):

		if self.lockFlag:
			return

		if 0 == self.pageSize:
			return

		(xLocal, yLocal) = self.middleBar.GetLocalPosition()
		self.curPos = float(yLocal - self.SCROLLBAR_BUTTON_HEIGHT - self.MIDDLE_BAR_UPPER_PLACE) / float(self.pageSize)

		self.eventScroll()

	def OnMouseLeftButtonDown(self):
		(xMouseLocalPosition, yMouseLocalPosition) = self.GetMouseLocalPosition()
		pickedPos = yMouseLocalPosition - self.SCROLLBAR_BUTTON_HEIGHT - self.SCROLLBAR_MIDDLE_HEIGHT/2
		newPos = float(pickedPos) / float(self.pageSize)
		self.SetPos(newPos)

	def LockScroll(self):
		self.lockFlag = True

	def UnlockScroll(self):
		self.lockFlag = False

class ThinScrollBar(ScrollBar):

	def CreateScrollBar(self):
		middleBar = self.MiddleBar()
		middleBar.SetParent(self)
		middleBar.SetMoveEvent(__mem_func__(self.OnMove))
		middleBar.Show()
		middleBar.SetUpVisual("d:/ymir work/ui/public/scrollbar_thin_middle_button_01.sub")
		middleBar.SetOverVisual("d:/ymir work/ui/public/scrollbar_thin_middle_button_02.sub")
		middleBar.SetDownVisual("d:/ymir work/ui/public/scrollbar_thin_middle_button_03.sub")

		upButton = Button()
		upButton.SetParent(self)
		upButton.SetUpVisual("d:/ymir work/ui/public/scrollbar_thin_up_button_01.sub")
		upButton.SetOverVisual("d:/ymir work/ui/public/scrollbar_thin_up_button_02.sub")
		upButton.SetDownVisual("d:/ymir work/ui/public/scrollbar_thin_up_button_03.sub")
		upButton.SetEvent(__mem_func__(self.OnUp))
		upButton.Show()

		downButton = Button()
		downButton.SetParent(self)
		downButton.SetUpVisual("d:/ymir work/ui/public/scrollbar_thin_down_button_01.sub")
		downButton.SetOverVisual("d:/ymir work/ui/public/scrollbar_thin_down_button_02.sub")
		downButton.SetDownVisual("d:/ymir work/ui/public/scrollbar_thin_down_button_03.sub")
		downButton.SetEvent(__mem_func__(self.OnDown))
		downButton.Show()

		self.middleBar = middleBar
		self.upButton = upButton
		self.downButton = downButton

		self.SCROLLBAR_WIDTH = self.upButton.GetWidth()
		self.SCROLLBAR_MIDDLE_HEIGHT = self.middleBar.GetHeight()
		self.SCROLLBAR_BUTTON_WIDTH = self.upButton.GetWidth()
		self.SCROLLBAR_BUTTON_HEIGHT = self.upButton.GetHeight()
		self.MIDDLE_BAR_POS = 0
		self.MIDDLE_BAR_UPPER_PLACE = 0
		self.MIDDLE_BAR_DOWNER_PLACE = 0
		self.TEMP_SPACE = 0

	def UpdateBarSlot(self):
		pass

class SmallThinScrollBar(ScrollBar):

	def CreateScrollBar(self):
		middleBar = self.MiddleBar()
		middleBar.SetParent(self)
		middleBar.SetMoveEvent(__mem_func__(self.OnMove))
		middleBar.Show()
		middleBar.SetUpVisual("d:/ymir work/ui/public/scrollbar_small_thin_middle_button_01.sub")
		middleBar.SetOverVisual("d:/ymir work/ui/public/scrollbar_small_thin_middle_button_01.sub")
		middleBar.SetDownVisual("d:/ymir work/ui/public/scrollbar_small_thin_middle_button_01.sub")

		upButton = Button()
		upButton.SetParent(self)
		upButton.SetUpVisual("d:/ymir work/ui/public/scrollbar_small_thin_up_button_01.sub")
		upButton.SetOverVisual("d:/ymir work/ui/public/scrollbar_small_thin_up_button_02.sub")
		upButton.SetDownVisual("d:/ymir work/ui/public/scrollbar_small_thin_up_button_03.sub")
		upButton.SetEvent(__mem_func__(self.OnUp))
		upButton.Show()

		downButton = Button()
		downButton.SetParent(self)
		downButton.SetUpVisual("d:/ymir work/ui/public/scrollbar_small_thin_down_button_01.sub")
		downButton.SetOverVisual("d:/ymir work/ui/public/scrollbar_small_thin_down_button_02.sub")
		downButton.SetDownVisual("d:/ymir work/ui/public/scrollbar_small_thin_down_button_03.sub")
		downButton.SetEvent(__mem_func__(self.OnDown))
		downButton.Show()

		self.middleBar = middleBar
		self.upButton = upButton
		self.downButton = downButton

		self.SCROLLBAR_WIDTH = self.upButton.GetWidth()
		self.SCROLLBAR_MIDDLE_HEIGHT = self.middleBar.GetHeight()
		self.SCROLLBAR_BUTTON_WIDTH = self.upButton.GetWidth()
		self.SCROLLBAR_BUTTON_HEIGHT = self.upButton.GetHeight()
		self.MIDDLE_BAR_POS = 0
		self.MIDDLE_BAR_UPPER_PLACE = 0
		self.MIDDLE_BAR_DOWNER_PLACE = 0
		self.TEMP_SPACE = 0

	def UpdateBarSlot(self):
		pass

class SliderBar(Window):

	def __init__(self):
		Window.__init__(self)

		self.curPos = 1.0
		self.pageSize = 1.0
		self.eventChange = None

		self.__CreateBackGroundImage()
		self.__CreateCursor()

	def __del__(self):
		Window.__del__(self)

	def __CreateBackGroundImage(self):
		img = ImageBox()
		img.SetParent(self)
		img.LoadImage("d:/ymir work/ui/game/windows/sliderbar.sub")
		img.Show()
		self.backGroundImage = img

		##
		self.SetSize(self.backGroundImage.GetWidth(), self.backGroundImage.GetHeight())

	def __CreateCursor(self):
		cursor = DragButton()
		cursor.AddFlag("movable")
		cursor.AddFlag("restrict_y")
		cursor.SetParent(self)
		cursor.SetMoveEvent(__mem_func__(self.__OnMove))
		cursor.SetUpVisual("d:/ymir work/ui/game/windows/sliderbar_cursor.sub")
		cursor.SetOverVisual("d:/ymir work/ui/game/windows/sliderbar_cursor.sub")
		cursor.SetDownVisual("d:/ymir work/ui/game/windows/sliderbar_cursor.sub")
		cursor.Show()
		self.cursor = cursor

		##
		self.cursor.SetRestrictMovementArea(0, 0, self.backGroundImage.GetWidth(), 0)
		self.pageSize = self.backGroundImage.GetWidth() - self.cursor.GetWidth()

	def __OnMove(self):
		(xLocal, yLocal) = self.cursor.GetLocalPosition()
		self.curPos = float(xLocal) / float(self.pageSize)

		if self.eventChange:
			self.eventChange()

	def SetSliderPos(self, pos):
		self.curPos = pos
		self.cursor.SetPosition(int(self.pageSize * pos), 0)

	def GetSliderPos(self):
		return self.curPos

	def SetEvent(self, event):
		self.eventChange = event

	def Enable(self):
		self.cursor.Show()

	def Disable(self):
		self.cursor.Hide()

class ListBox(Window):

	TEMPORARY_PLACE = 3

	def __init__(self, layer = "UI"):
		Window.__init__(self, layer)
		self.overLine = -1
		self.selectedLine = -1
		self.width = 0
		self.height = 0
		self.stepSize = 17
		self.basePos = 0
		self.showLineCount = 0
		self.itemCenterAlign = True
		self.itemList = []
		self.keyDict = {}
		self.textDict = {}
		self.event = lambda *arg: None
	def __del__(self):
		Window.__del__(self)

	def SetWidth(self, width):
		self.SetSize(width, self.height)

	def SetSize(self, width, height):
		Window.SetSize(self, width, height)
		self.width = width
		self.height = height

	def SetTextCenterAlign(self, flag):
		self.itemCenterAlign = flag

	def SetBasePos(self, pos):
		self.basePos = pos
		self._LocateItem()

	def ClearItem(self):
		self.keyDict = {}
		self.textDict = {}
		self.itemList = []
		self.overLine = -1
		self.selectedLine = -1

	def InsertItem(self, number, text):
		self.keyDict[len(self.itemList)] = number
		self.textDict[len(self.itemList)] = text

		textLine = TextLine()
		textLine.SetParent(self)
		textLine.SetText(text)
		textLine.Show()

		if self.itemCenterAlign:
			textLine.SetWindowHorizontalAlignCenter()
			textLine.SetHorizontalAlignCenter()

		self.itemList.append(textLine)

		self._LocateItem()

	def ChangeItem(self, number, text):
		for key, value in list(self.keyDict.items()):
			if value == number:
				self.textDict[key] = text

				if number < len(self.itemList):
					self.itemList[key].SetText(text)

				return

	def LocateItem(self):
		self._LocateItem()

	def _LocateItem(self):

		skipCount = self.basePos
		yPos = 0
		self.showLineCount = 0

		for textLine in self.itemList:
			textLine.Hide()

			if skipCount > 0:
				skipCount -= 1
				continue

			if app.IsRTL():
				w, h = textLine.GetTextSize()
				textLine.SetPosition(w+10, yPos + 3)
			else:
				textLine.SetPosition(0, yPos + 3)

			yPos += self.stepSize

			if yPos <= self.GetHeight():
				self.showLineCount += 1
				textLine.Show()

	def ArrangeItem(self):
		self.SetSize(self.width, len(self.itemList) * self.stepSize)
		self._LocateItem()

	def GetViewItemCount(self):
		return int(self.GetHeight() // self.stepSize)

	def GetItemCount(self):
		return len(self.itemList)

	def SetEvent(self, event):
		self.event = event

	def SelectItem(self, line):

		if line not in self.keyDict:
			return

		if line == self.selectedLine:
			return

		self.selectedLine = line
		self.event(self.keyDict.get(line, 0), self.textDict.get(line, "None"))

	def GetSelectedItem(self):
		return self.keyDict.get(self.selectedLine, 0)

	def OnMouseLeftButtonDown(self):
		if self.overLine < 0:
			return

	def OnMouseLeftButtonUp(self):
		if self.overLine >= 0:
			self.SelectItem(self.overLine+self.basePos)

	def OnUpdate(self):

		self.overLine = -1

		if self.IsIn():
			x, y = self.GetGlobalPosition()
			height = self.GetHeight()
			xMouse, yMouse = wndMgr.GetMousePosition()

			if yMouse - y < height - 1:
				self.overLine = (yMouse - y) // self.stepSize

				if self.overLine < 0:
					self.overLine = -1
				if self.overLine >= len(self.itemList):
					self.overLine = -1

	def OnRender(self):
		xRender, yRender = self.GetGlobalPosition()
		yRender -= self.TEMPORARY_PLACE
		widthRender = self.width
		heightRender = self.height + self.TEMPORARY_PLACE*2

		if -1 != self.overLine:
			grp.SetColor(HALF_WHITE_COLOR)
			grp.RenderBar(xRender + 2, yRender + self.overLine*self.stepSize + 4, self.width - 3, self.stepSize)				

		if -1 != self.selectedLine:
			if self.selectedLine >= self.basePos:
				if self.selectedLine - self.basePos < self.showLineCount:
					grp.SetColor(SELECT_COLOR)
					grp.RenderBar(xRender + 2, yRender + (self.selectedLine-self.basePos)*self.stepSize + 4, self.width - 3, self.stepSize)



class ListBox2(ListBox):
	def __init__(self, *args, **kwargs):
		ListBox.__init__(self, *args, **kwargs)
		self.rowCount = 10
		self.barWidth = 0
		self.colCount = 0

	def SetRowCount(self, rowCount):
		self.rowCount = rowCount

	def SetSize(self, width, height):
		ListBox.SetSize(self, width, height)
		self._RefreshForm()

	def ClearItem(self):
		ListBox.ClearItem(self)
		self._RefreshForm()

	def InsertItem(self, *args, **kwargs):
		ListBox.InsertItem(self, *args, **kwargs)
		self._RefreshForm()

	def OnUpdate(self):
		mpos = wndMgr.GetMousePosition()
		self.overLine = self._CalcPointIndex(mpos)

	def OnRender(self):
		x, y = self.GetGlobalPosition()
		pos = (x + 2, y)

		if -1 != self.overLine:
			grp.SetColor(HALF_WHITE_COLOR)
			self._RenderBar(pos, self.overLine)

		if -1 != self.selectedLine:
			if self.selectedLine >= self.basePos:
				if self.selectedLine - self.basePos < self.showLineCount:
					grp.SetColor(SELECT_COLOR)
					self._RenderBar(pos, self.selectedLine-self.basePos)

	def _CalcPointIndex(self, mpos):
		if self.IsIn():
			px, py = mpos
			gx, gy = self.GetGlobalPosition()
			lx, ly = px - gx, py - gy

			col = lx // self.barWidth
			row = ly // self.stepSize
			idx = col * self.rowCount + row
			if col >= 0 and col < self.colCount:
				if row >= 0 and row < self.rowCount:
					if idx >= 0 and idx < len(self.itemList):
						return idx
		
		return -1

	def _CalcRenderPos(self, pos, idx):
		x, y = pos
		row = idx % self.rowCount
		col = idx // self.rowCount
		return (x + col * self.barWidth, y + row * self.stepSize)

	def _RenderBar(self, basePos, idx):
		x, y = self._CalcRenderPos(basePos, idx)
		grp.RenderBar(x, y, self.barWidth - 3, self.stepSize)

	def _LocateItem(self):
		pos = (0, self.TEMPORARY_PLACE)

		self.showLineCount = 0
		for textLine in self.itemList:
			x, y = self._CalcRenderPos(pos, self.showLineCount)
			textLine.SetPosition(x, y)
			textLine.Show()

			self.showLineCount += 1

	def _RefreshForm(self):
		if len(self.itemList) % self.rowCount:
			self.colCount = len(self.itemList) // self.rowCount + 1
		else:
			self.colCount = len(self.itemList) // self.rowCount

		if self.colCount:
			self.barWidth = self.width // self.colCount
		else:
			self.barWidth = self.width


class ComboBox(Window):

	class ListBoxWithBoard(ListBox):

		def __init__(self, layer):
			ListBox.__init__(self, layer)

		def OnRender(self):
			xRender, yRender = self.GetGlobalPosition()
			yRender -= self.TEMPORARY_PLACE
			widthRender = self.width
			heightRender = self.height + self.TEMPORARY_PLACE*2
			grp.SetColor(BACKGROUND_COLOR)
			grp.RenderBar(xRender, yRender, widthRender, heightRender)
			grp.SetColor(DARK_COLOR)
			grp.RenderLine(xRender, yRender, widthRender, 0)
			grp.RenderLine(xRender, yRender, 0, heightRender)
			grp.SetColor(BRIGHT_COLOR)
			grp.RenderLine(xRender, yRender+heightRender, widthRender, 0)
			grp.RenderLine(xRender+widthRender, yRender, 0, heightRender)

			ListBox.OnRender(self)

	def __init__(self):
		Window.__init__(self)
		self.x = 0
		self.y = 0
		self.width = 0
		self.height = 0
		self.isSelected = False
		self.isOver = False
		self.isListOpened = False
		self.event = lambda *arg: None
		self.enable = True

		self.textLine = MakeTextLine(self)
		self.textLine.SetText(localeInfo.UI_ITEM)

		self.listBox = self.ListBoxWithBoard("TOP_MOST")
		self.listBox.SetPickAlways()
		self.listBox.SetParent(self)
		self.listBox.SetEvent(__mem_func__(self.OnSelectItem))
		self.listBox.Hide()

	def __del__(self):
		Window.__del__(self)

	def Destroy(self):
		self.textLine = None
		self.listBox = None

	def SetPosition(self, x, y):
		ix = int(x)
		iy = int(y)
		Window.SetPosition(self, ix, iy)
		self.x = ix
		self.y = iy
		self.__ArrangeListBox()

	def SetSize(self, width, height):
		Window.SetSize(self, width, height)
		self.width = width
		self.height = height
		self.textLine.UpdateRect()
		self.__ArrangeListBox()

	def __ArrangeListBox(self):
		self.listBox.SetPosition(0, self.height + 5)
		self.listBox.SetWidth(self.width)

	def Enable(self):
		self.enable = True

	def Disable(self):
		self.enable = False
		self.textLine.SetText("")
		self.CloseListBox()

	def SetEvent(self, event):
		self.event = event

	def ClearItem(self):
		self.CloseListBox()
		self.listBox.ClearItem()

	def InsertItem(self, index, name):
		self.listBox.InsertItem(index, name)
		self.listBox.ArrangeItem()

	def SetCurrentItem(self, text):
		self.textLine.SetText(text)

	def SelectItem(self, key):
		self.listBox.SelectItem(key)

	def OnSelectItem(self, index, name):

		self.CloseListBox()
		self.event(index)

	def CloseListBox(self):
		self.isListOpened = False
		self.listBox.Hide()

	def OnMouseLeftButtonDown(self):

		if not self.enable:
			return

		self.isSelected = True

	def OnMouseLeftButtonUp(self):

		if not self.enable:
			return

		self.isSelected = False

		if self.isListOpened:
			self.CloseListBox()
		else:
			if self.listBox.GetItemCount() > 0:
				self.isListOpened = True
				self.listBox.Show()
				self.__ArrangeListBox()

	def OnUpdate(self):

		if not self.enable:
			return

		if self.IsIn():
			self.isOver = True
		else:
			self.isOver = False

	def OnRender(self):
		self.x, self.y = self.GetGlobalPosition()
		xRender = self.x
		yRender = self.y
		widthRender = self.width
		heightRender = self.height
		grp.SetColor(BACKGROUND_COLOR)
		grp.RenderBar(xRender, yRender, widthRender, heightRender)
		grp.SetColor(DARK_COLOR)
		grp.RenderLine(xRender, yRender, widthRender, 0)
		grp.RenderLine(xRender, yRender, 0, heightRender)
		grp.SetColor(BRIGHT_COLOR)
		grp.RenderLine(xRender, yRender+heightRender, widthRender, 0)
		grp.RenderLine(xRender+widthRender, yRender, 0, heightRender)

		if self.isOver:
			grp.SetColor(HALF_WHITE_COLOR)
			grp.RenderBar(xRender + 2, yRender + 3, self.width - 3, heightRender - 5)

			if self.isSelected:
				grp.SetColor(WHITE_COLOR)
				grp.RenderBar(xRender + 2, yRender + 3, self.width - 3, heightRender - 5)

###################################################################################################
## Python Script Loader
###################################################################################################

class ScriptWindow(Window):
	def __init__(self, layer = "UI"):
		Window.__init__(self, layer)
		self.Children = []
		self.ElementDictionary = {}
	def __del__(self):
		Window.__del__(self)

	def ClearDictionary(self):
		self.Children = []
		self.ElementDictionary = {}
	def InsertChild(self, name, child):
		self.ElementDictionary[name] = child

	def IsChild(self, name):
		return name in self.ElementDictionary
	def GetChild(self, name):
		return self.ElementDictionary[name]

	def GetChild2(self, name):
		return self.ElementDictionary.get(name, None)


class PythonScriptLoader(object):

	BODY_KEY_LIST = ( "x", "y", "width", "height" )

	#####

	DEFAULT_KEY_LIST = ( "type", "x", "y", )
	WINDOW_KEY_LIST = ( "width", "height", )
	IMAGE_KEY_LIST = ( "image", )
	EXPANDED_IMAGE_KEY_LIST = ( "image", )
	ANI_IMAGE_KEY_LIST = ( "images", )
	SLOT_KEY_LIST = ( "width", "height", "slot", )
	CANDIDATE_LIST_KEY_LIST = ( "item_step", "item_xsize", "item_ysize", )
	GRID_TABLE_KEY_LIST = ( "start_index", "x_count", "y_count", "x_step", "y_step", )
	EDIT_LINE_KEY_LIST = ( "width", "height", "input_limit", )
	COMBO_BOX_KEY_LIST = ( "width", "height", "item", )
	TITLE_BAR_KEY_LIST = ( "width", )
	HORIZONTAL_BAR_KEY_LIST = ( "width", )
	BOARD_KEY_LIST = ( "width", "height", )
	BOARD_WITH_TITLEBAR_KEY_LIST = ( "width", "height", "title", )
	BOX_KEY_LIST = ( "width", "height", )
	BAR_KEY_LIST = ( "width", "height", )
	LINE_KEY_LIST = ( "width", "height", )
	SLOTBAR_KEY_LIST = ( "width", "height", )
	GAUGE_KEY_LIST = ( "width", "color", )
	SCROLLBAR_KEY_LIST = ( "size", )
	LIST_BOX_KEY_LIST = ( "width", "height", )

	def __init__(self):
		self.Clear()

	def Clear(self):
		self.ScriptDictionary = { "SCREEN_WIDTH" : wndMgr.GetScreenWidth(), "SCREEN_HEIGHT" : wndMgr.GetScreenHeight() }
		self.InsertFunction = 0

	def LoadScriptFile(self, window, FileName):
		import exception
		self.Clear()

		print(("===== Load Script File : %s" % (FileName)))

		try:
			# chr, player ���� sandbox ������ import�� ������ �ʱ� ������,(���� �ǿ��� ������ �ſ� ŭ.)
			#  �̸� script dictionary�� �ʿ��� ����� �־���´�.
			import chr
			import player
			import app
			self.ScriptDictionary["PLAYER_NAME_MAX_LEN"] = chr.PLAYER_NAME_MAX_LEN
			self.ScriptDictionary["DRAGON_SOUL_EQUIPMENT_SLOT_START"] = player.DRAGON_SOUL_EQUIPMENT_SLOT_START
			self.ScriptDictionary["LOCALE_PATH"] = app.GetLocalePath()
			self.ScriptDictionary["LOCALE_PATH_COMMON"] = app.GetLocalePathCommon()
			exec(compile(open(FileName, "rb").read(), FileName, 'exec'), self.ScriptDictionary)
		except IOError as err:
			import sys
			import dbg			
			dbg.TraceError("Failed to load script file : %s" % (FileName))
			dbg.TraceError("error  : %s" % (err))
			exception.Abort("LoadScriptFile1")
		except RuntimeError as err:
			import sys
			import dbg			
			dbg.TraceError("Failed to load script file : %s" % (FileName))
			dbg.TraceError("error  : %s" % (err))
			exception.Abort("LoadScriptFile2")
		except:
			import sys
			import dbg			
			dbg.TraceError("Failed to load script file : %s" % (FileName))
			exception.Abort("LoadScriptFile!!!!!!!!!!!!!!")
		
		#####

		Body = self.ScriptDictionary["window"]
		self.CheckKeyList("window", Body, self.BODY_KEY_LIST)

		# [C-DESIGN-j] einfache Dialoge werden breiter, wenn Beschriftungen oder Titel nicht passen
		if os.path.basename(FileName.replace("\\", "/")).lower() in LABEL_WIDEN_LAYOUTS:
			try:
				WidenScriptForLabels(Body)
			except Exception as err:
				dbg.TraceError("WidenScriptForLabels %s: %s" % (FileName, err))

		window.ClearDictionary()
		self.InsertFunction = window.InsertChild

		window.SetPosition(int(Body["x"]), int(Body["y"]))

		if app.IsRTL():
			w = wndMgr.GetScreenWidth()
			h = wndMgr.GetScreenHeight()
			if "width" in Body:
				w = int(Body["width"])
			if "height" in Body:
				h = int(Body["height"])

			window.SetSize(w, h)
		else:
			window.SetSize(int(Body["width"]), int(Body["height"]))
			if True == ("style" in Body):
				for StyleList in Body["style"]:
					window.AddFlag(StyleList)

		self.LoadChildren(window, Body)

	def LoadChildren(self, parent, dicChildren):
		if app.IsRTL():
			parent.AddFlag("rtl")

		if True == ("style" in dicChildren):
			for style in dicChildren["style"]:
				parent.AddFlag(style)

		if False == ("children" in dicChildren):
			return False

		Index = 0

		ChildrenList = dicChildren["children"]
		parent.Children = list(range(len(ChildrenList)))
		for ElementValue in ChildrenList:
			try:
				Name = ElementValue["name"]				
			except KeyError:
				Name = ElementValue["name"] = "NONAME"
				
			try:
				Type = ElementValue["type"]
			except KeyError:								
				Type = ElementValue["type"] = "window"				

			if False == self.CheckKeyList(Name, ElementValue, self.DEFAULT_KEY_LIST):
				del parent.Children[Index]
				continue

			if Type == "window":
				parent.Children[Index] = ScriptWindow()
				parent.Children[Index].SetParent(parent)
				self.LoadElementWindow(parent.Children[Index], ElementValue, parent)

			elif Type == "button":
				parent.Children[Index] = Button()
				parent.Children[Index].SetParent(parent)
				self.LoadElementButton(parent.Children[Index], ElementValue, parent)

			elif Type == "radio_button":
				parent.Children[Index] = RadioButton()
				parent.Children[Index].SetParent(parent)
				self.LoadElementButton(parent.Children[Index], ElementValue, parent)

			elif Type == "toggle_button":
				parent.Children[Index] = ToggleButton()
				parent.Children[Index].SetParent(parent)
				self.LoadElementButton(parent.Children[Index], ElementValue, parent)

			elif Type == "mark":
				parent.Children[Index] = MarkBox()
				parent.Children[Index].SetParent(parent)
				self.LoadElementMark(parent.Children[Index], ElementValue, parent)

			elif Type == "image":
				parent.Children[Index] = ImageBox()
				parent.Children[Index].SetParent(parent)
				self.LoadElementImage(parent.Children[Index], ElementValue, parent)

			elif Type == "expanded_image":
				parent.Children[Index] = ExpandedImageBox()
				parent.Children[Index].SetParent(parent)
				self.LoadElementExpandedImage(parent.Children[Index], ElementValue, parent)

			elif Type == "ani_image":
				parent.Children[Index] = AniImageBox()
				parent.Children[Index].SetParent(parent)
				self.LoadElementAniImage(parent.Children[Index], ElementValue, parent)

			elif Type == "slot":
				parent.Children[Index] = SlotWindow()
				parent.Children[Index].SetParent(parent)
				self.LoadElementSlot(parent.Children[Index], ElementValue, parent)

			elif Type == "candidate_list":
				parent.Children[Index] = CandidateListBox()
				parent.Children[Index].SetParent(parent)
				self.LoadElementCandidateList(parent.Children[Index], ElementValue, parent)

			elif Type == "grid_table":
				parent.Children[Index] = GridSlotWindow()
				parent.Children[Index].SetParent(parent)
				self.LoadElementGridTable(parent.Children[Index], ElementValue, parent)

			elif Type == "text":
				parent.Children[Index] = TextLine()
				parent.Children[Index].SetParent(parent)
				self.LoadElementText(parent.Children[Index], ElementValue, parent)

			elif Type == "editline":
				parent.Children[Index] = EditLine()
				parent.Children[Index].SetParent(parent)
				self.LoadElementEditLine(parent.Children[Index], ElementValue, parent)

			elif Type == "titlebar":
				parent.Children[Index] = TitleBar()
				parent.Children[Index].SetParent(parent)
				self.LoadElementTitleBar(parent.Children[Index], ElementValue, parent)

			elif Type == "horizontalbar":
				parent.Children[Index] = HorizontalBar()
				parent.Children[Index].SetParent(parent)
				self.LoadElementHorizontalBar(parent.Children[Index], ElementValue, parent)

			elif Type == "board":
				parent.Children[Index] = Board()
				parent.Children[Index].SetParent(parent)
				self.LoadElementBoard(parent.Children[Index], ElementValue, parent)

			elif Type == "board_with_titlebar":
				parent.Children[Index] = BoardWithTitleBar()
				parent.Children[Index].SetParent(parent)
				self.LoadElementBoardWithTitleBar(parent.Children[Index], ElementValue, parent)

			elif Type == "thinboard":
				parent.Children[Index] = ThinBoard()
				parent.Children[Index].SetParent(parent)
				self.LoadElementThinBoard(parent.Children[Index], ElementValue, parent)

			elif Type == "box":
				parent.Children[Index] = Box()
				parent.Children[Index].SetParent(parent)
				self.LoadElementBox(parent.Children[Index], ElementValue, parent)

			elif Type == "bar":
				parent.Children[Index] = Bar()
				parent.Children[Index].SetParent(parent)
				self.LoadElementBar(parent.Children[Index], ElementValue, parent)

			elif Type == "line":
				parent.Children[Index] = Line()
				parent.Children[Index].SetParent(parent)
				self.LoadElementLine(parent.Children[Index], ElementValue, parent)

			elif Type == "slotbar":
				parent.Children[Index] = SlotBar()
				parent.Children[Index].SetParent(parent)
				self.LoadElementSlotBar(parent.Children[Index], ElementValue, parent)

			elif Type == "gauge":
				parent.Children[Index] = Gauge()
				parent.Children[Index].SetParent(parent)
				self.LoadElementGauge(parent.Children[Index], ElementValue, parent)

			elif Type == "scrollbar":
				parent.Children[Index] = ScrollBar()
				parent.Children[Index].SetParent(parent)
				self.LoadElementScrollBar(parent.Children[Index], ElementValue, parent)

			elif Type == "thin_scrollbar":
				parent.Children[Index] = ThinScrollBar()
				parent.Children[Index].SetParent(parent)
				self.LoadElementScrollBar(parent.Children[Index], ElementValue, parent)

			elif Type == "small_thin_scrollbar":
				parent.Children[Index] = SmallThinScrollBar()
				parent.Children[Index].SetParent(parent)
				self.LoadElementScrollBar(parent.Children[Index], ElementValue, parent)

			elif Type == "sliderbar":
				parent.Children[Index] = SliderBar()
				parent.Children[Index].SetParent(parent)
				self.LoadElementSliderBar(parent.Children[Index], ElementValue, parent)

			elif Type == "listbox":
				parent.Children[Index] = ListBox()
				parent.Children[Index].SetParent(parent)
				self.LoadElementListBox(parent.Children[Index], ElementValue, parent)

			elif Type == "listbox2":
				parent.Children[Index] = ListBox2()
				parent.Children[Index].SetParent(parent)
				self.LoadElementListBox2(parent.Children[Index], ElementValue, parent)
			elif Type == "listboxex":
				parent.Children[Index] = ListBoxEx()
				parent.Children[Index].SetParent(parent)
				self.LoadElementListBoxEx(parent.Children[Index], ElementValue, parent)

			else:
				Index += 1
				continue

			parent.Children[Index].SetWindowName(Name)
			if 0 != self.InsertFunction:
				self.InsertFunction(Name, parent.Children[Index])

			self.LoadChildren(parent.Children[Index], ElementValue)
			Index += 1

		# [C-DESIGN-i] gewachsene Knoepfe einer Zeile gegen ihre Nachbarn verteilen
		FitButtonRows(parent)
		# [C-DESIGN-j] Beschriftungen, die trotzdem ueberstehen: "..." + Tooltip
		FitLabels(parent)

	def CheckKeyList(self, name, value, key_list):

		for DataKey in key_list:
			if False == (DataKey in value):
				print(("Failed to find data key", "[" + name + "/" + DataKey + "]"))
				return False

		return True

	def LoadDefaultData(self, window, value, parentWindow):
		loc_x = int(value["x"])
		loc_y = int(value["y"])
		if "vertical_align" in value:
			if "center" == value["vertical_align"]:
				window.SetWindowVerticalAlignCenter()
			elif "bottom" == value["vertical_align"]:
				window.SetWindowVerticalAlignBottom()

		if parentWindow.IsRTL():
			# [C-DESIGN-i] gewachsener Knopf: mit der Bildbreite spiegeln, das Wachsen (mittig) macht Button.SetPosition
			mirrorWidth = window.sw2Base if isinstance(window, Button) and window.sw2Grow else window.GetWidth()
			loc_x = int(value["x"]) + mirrorWidth
			if "horizontal_align" in value:
				if "center" == value["horizontal_align"]:
					window.SetWindowHorizontalAlignCenter()
					loc_x = - int(value["x"])
				elif "right" == value["horizontal_align"]:
					window.SetWindowHorizontalAlignLeft()
					loc_x = int(value["x"]) - mirrorWidth
					## loc_x = parentWindow.GetWidth() - int(value["x"]) + window.GetWidth()
			else:
				window.SetWindowHorizontalAlignRight()

			if "all_align" in value:
				window.SetWindowVerticalAlignCenter()
				window.SetWindowHorizontalAlignCenter()
				loc_x = - int(value["x"])
		else:
			if "horizontal_align" in value:
				if "center" == value["horizontal_align"]:
					window.SetWindowHorizontalAlignCenter()
				elif "right" == value["horizontal_align"]:
					window.SetWindowHorizontalAlignRight()

		window.SetPosition(loc_x, loc_y)
		window.Show()

	## Window
	def LoadElementWindow(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.WINDOW_KEY_LIST):
			return False

		window.SetSize(int(value["width"]), int(value["height"]))
		self.LoadDefaultData(window, value, parentWindow)

		return True

	## Button
	def LoadElementButton(self, window, value, parentWindow):

		if "width" in value and "height" in value:
			window.SetSize(int(value["width"]), int(value["height"]))

		if True == ("default_image" in value):
			window.SetUpVisual(value["default_image"])
		if True == ("over_image" in value):
			window.SetOverVisual(value["over_image"])
		if True == ("down_image" in value):
			window.SetDownVisual(value["down_image"])
		if True == ("disable_image" in value):
			window.SetDisableVisual(value["disable_image"])

		if True == ("text" in value):
			if True == ("text_height" in value):
				window.SetText(value["text"], value["text_height"])
			else:
				window.SetText(value["text"])

			if "text_color" in value:
				window.SetTextColor(value["text_color"])

		if True == ("tooltip_text" in value):
			if True == ("tooltip_x" in value) and True == ("tooltip_y" in value):
				window.SetToolTipText(value["tooltip_text"], int(value["tooltip_x"]), int(value["tooltip_y"]))
			else:
				window.SetToolTipText(value["tooltip_text"])

		self.LoadDefaultData(window, value, parentWindow)

		return True

	## Mark
	def LoadElementMark(self, window, value, parentWindow):

		#if False == self.CheckKeyList(value["name"], value, self.MARK_KEY_LIST):
		#	return False

		self.LoadDefaultData(window, value, parentWindow)

		return True

	## Image
	def LoadElementImage(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.IMAGE_KEY_LIST):
			return False

		window.LoadImage(value["image"])
		self.LoadDefaultData(window, value, parentWindow)

		return True

	## AniImage
	def LoadElementAniImage(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.ANI_IMAGE_KEY_LIST):
			return False

		if True == ("delay" in value):
			window.SetDelay(value["delay"])

		for image in value["images"]:
			window.AppendImage(image)

		if "width" in value and "height" in value:
			window.SetSize(value["width"], value["height"])

		self.LoadDefaultData(window, value, parentWindow)

		return True

	## Expanded Image
	def LoadElementExpandedImage(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.EXPANDED_IMAGE_KEY_LIST):
			return False

		window.LoadImage(value["image"])

		if True == ("x_origin" in value) and True == ("y_origin" in value):
			window.SetOrigin(float(value["x_origin"]), float(value["y_origin"]))

		if True == ("x_scale" in value) and True == ("y_scale" in value):
			window.SetScale(float(value["x_scale"]), float(value["y_scale"]))

		if True == ("rect" in value):
			RenderingRect = value["rect"]
			window.SetRenderingRect(RenderingRect[0], RenderingRect[1], RenderingRect[2], RenderingRect[3])

		if True == ("mode" in value):
			mode = value["mode"]
			if "MODULATE" == mode:
				window.SetRenderingMode(wndMgr.RENDERING_MODE_MODULATE)

		self.LoadDefaultData(window, value, parentWindow)

		return True

	## Slot
	def LoadElementSlot(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.SLOT_KEY_LIST):
			return False

		global_x = int(value["x"])
		global_y = int(value["y"])
		global_width = int(value["width"])
		global_height = int(value["height"])

		window.SetPosition(global_x, global_y)
		window.SetSize(global_width, global_height)
		window.Show()

		r = 1.0
		g = 1.0
		b = 1.0
		a = 1.0

		if True == ("image_r" in value) and \
			True == ("image_g" in value) and \
			True == ("image_b" in value) and \
			True == ("image_a" in value):
			r = float(value["image_r"])
			g = float(value["image_g"])
			b = float(value["image_b"])
			a = float(value["image_a"])

		SLOT_ONE_KEY_LIST = ("index", "x", "y", "width", "height")

		for slot in value["slot"]:
			if True == self.CheckKeyList(value["name"] + " - one", slot, SLOT_ONE_KEY_LIST):
				wndMgr.AppendSlot(window.hWnd,
									int(slot["index"]),
									int(slot["x"]),
									int(slot["y"]),
									int(slot["width"]),
									int(slot["height"]))

		if True == ("image" in value):
			wndMgr.SetSlotBaseImage(window.hWnd,
									value["image"],
									r, g, b, a)

		return True

	def LoadElementCandidateList(self, window, value, parentWindow):
		if False == self.CheckKeyList(value["name"], value, self.CANDIDATE_LIST_KEY_LIST):
			return False

		window.SetPosition(int(value["x"]), int(value["y"]))
		window.SetItemSize(int(value["item_xsize"]), int(value["item_ysize"]))
		window.SetItemStep(int(value["item_step"]))		
		window.Show()

		return True
				
	## Table
	def LoadElementGridTable(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.GRID_TABLE_KEY_LIST):
			return False

		xBlank = 0
		yBlank = 0
		if True == ("x_blank" in value):
			xBlank = int(value["x_blank"])
		if True == ("y_blank" in value):
			yBlank = int(value["y_blank"])

		if app.IsRTL():
			pass
		else:
			window.SetPosition(int(value["x"]), int(value["y"]))

		window.ArrangeSlot(	int(value["start_index"]),
							int(value["x_count"]),
							int(value["y_count"]),
							int(value["x_step"]),
							int(value["y_step"]),
							xBlank,
							yBlank)
		if True == ("image" in value):
			r = 1.0
			g = 1.0
			b = 1.0
			a = 1.0
			if True == ("image_r" in value) and \
				True == ("image_g" in value) and \
				True == ("image_b" in value) and \
				True == ("image_a" in value):
				r = float(value["image_r"])
				g = float(value["image_g"])
				b = float(value["image_b"])
				a = float(value["image_a"])
			wndMgr.SetSlotBaseImage(window.hWnd, value["image"], r, g, b, a)

		if True == ("style" in value):
			if "select" == value["style"]:
				wndMgr.SetSlotStyle(window.hWnd, wndMgr.SLOT_STYLE_SELECT)

		if app.IsRTL():
			self.LoadDefaultData(window, value, parentWindow)
		else:
			window.Show()

		return True

	## Text
	def LoadElementText(self, window, value, parentWindow):

		if "fontsize" in value:
			fontSize = value["fontsize"]

			if "LARGE" == fontSize:
				window.SetFontName(localeInfo.UI_DEF_FONT_LARGE)

		elif "fontname" in value:
			fontName = value["fontname"]
			window.SetFontName(fontName)

		elif isinstance(parentWindow, TitleBar): # [C-DESIGN-f] Fenstertitel in der Titelschrift
			window.SetFontName(GetTitleFontName())
			window.sw2TitleFont = GetTitleFontName() # [C-DESIGN-j]
			parentWindow.sw2TitleText = window

		if "text_horizontal_align" in value:
			if "left" == value["text_horizontal_align"]:
				window.SetHorizontalAlignLeft()
			elif "center" == value["text_horizontal_align"]:
				window.SetHorizontalAlignCenter()
			elif "right" == value["text_horizontal_align"]:
				window.SetHorizontalAlignRight()

		if "text_vertical_align" in value:
			if "top" == value["text_vertical_align"]:
				window.SetVerticalAlignTop()
			elif "center" == value["text_vertical_align"]:
				window.SetVerticalAlignCenter()
			elif "bottom" == value["text_vertical_align"]:
				window.SetVerticalAlignBottom()

		if "all_align" in value:
			window.SetHorizontalAlignCenter()
			window.SetVerticalAlignCenter()
			window.SetWindowHorizontalAlignCenter()
			window.SetWindowVerticalAlignCenter()

		if "r" in value and "g" in value and "b" in value:
			window.SetFontColor(float(value["r"]), float(value["g"]), float(value["b"]))
		elif "color" in value:
			window.SetPackedFontColor(value["color"])
		elif isinstance(parentWindow, TitleBar): # [C-DESIGN-f] Titel Silber wie die Website-Ueberschriften
			window.SetFontColor(*TITLE_TEXT_RGB)
		else:
			window.SetFontColor(0.8549, 0.8549, 0.8549)

		if "outline" in value:
			if value["outline"]:
				window.SetOutline()
		if True == ("text" in value):
			window.SetText(value["text"])

		self.LoadDefaultData(window, value, parentWindow)

		if "text" in value and isinstance(parentWindow, TitleBar) and not ("fontsize" in value or "fontname" in value):
			FitTitleFont(window, parentWindow.GetWidth() - TITLE_CLOSE_SPACE, parentWindow) # [C-DESIGN-f], [C-DESIGN-j] nach der Lage (Tooltip-Flaeche)

		return True

	## EditLine
	def LoadElementEditLine(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.EDIT_LINE_KEY_LIST):
			return False


		if "secret_flag" in value:
			window.SetSecret(value["secret_flag"])
		if "only_number" in value:
			if value["only_number"]:
				window.SetNumberMode()
		if "enable_ime" in value:
			window.SetIMEFlag(value["enable_ime"])
		if "limit_width" in value:
			window.SetLimitWidth(value["limit_width"])
		if "multi_line" in value:
			if value["multi_line"]:
				window.SetMultiLine()

		window.SetMax(int(value["input_limit"]))
		window.SetSize(int(value["width"]), int(value["height"]))
		self.LoadElementText(window, value, parentWindow)

		return True

	## TitleBar
	def LoadElementTitleBar(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.TITLE_BAR_KEY_LIST):
			return False

		window.MakeTitleBar(int(value["width"]), value.get("color", "red"))
		self.LoadDefaultData(window, value, parentWindow)

		return True

	## HorizontalBar
	def LoadElementHorizontalBar(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.HORIZONTAL_BAR_KEY_LIST):
			return False

		window.Create(int(value["width"]))
		self.LoadDefaultData(window, value, parentWindow)

		return True

	## Board
	def LoadElementBoard(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.BOARD_KEY_LIST):
			return False

		window.SetSize(int(value["width"]), int(value["height"]))
		self.LoadDefaultData(window, value, parentWindow)

		return True

	## Board With TitleBar
	def LoadElementBoardWithTitleBar(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.BOARD_WITH_TITLEBAR_KEY_LIST):
			return False

		window.SetSize(int(value["width"]), int(value["height"]))
		window.SetTitleName(value["title"])
		self.LoadDefaultData(window, value, parentWindow)

		return True

	## ThinBoard
	def LoadElementThinBoard(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.BOARD_KEY_LIST):
			return False

		window.SetSize(int(value["width"]), int(value["height"]))
		self.LoadDefaultData(window, value, parentWindow)

		return True

	## Box
	def LoadElementBox(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.BOX_KEY_LIST):
			return False

		if True == ("color" in value):
			window.SetColor(value["color"])

		window.SetSize(int(value["width"]), int(value["height"]))
		self.LoadDefaultData(window, value, parentWindow)

		return True

	## Bar
	def LoadElementBar(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.BAR_KEY_LIST):
			return False

		if True == ("color" in value):
			window.SetColor(value["color"])

		window.SetSize(int(value["width"]), int(value["height"]))
		self.LoadDefaultData(window, value, parentWindow)

		return True

	## Line
	def LoadElementLine(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.LINE_KEY_LIST):
			return False

		if True == ("color" in value):
			window.SetColor(value["color"])

		window.SetSize(int(value["width"]), int(value["height"]))
		self.LoadDefaultData(window, value, parentWindow)

		return True

	## Slot
	def LoadElementSlotBar(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.SLOTBAR_KEY_LIST):
			return False

		window.SetSize(int(value["width"]), int(value["height"]))
		self.LoadDefaultData(window, value, parentWindow)

		return True

	## Gauge
	def LoadElementGauge(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.GAUGE_KEY_LIST):
			return False

		window.MakeGauge(value["width"], value["color"])
		self.LoadDefaultData(window, value, parentWindow)

		return True

	## ScrollBar
	def LoadElementScrollBar(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.SCROLLBAR_KEY_LIST):
			return False

		window.SetScrollBarSize(value["size"])
		self.LoadDefaultData(window, value, parentWindow)

		return True

	## SliderBar
	def LoadElementSliderBar(self, window, value, parentWindow):

		self.LoadDefaultData(window, value, parentWindow)

		return True

	## ListBox
	def LoadElementListBox(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.LIST_BOX_KEY_LIST):
			return False

		if "item_align" in value:
			window.SetTextCenterAlign(value["item_align"])

		window.SetSize(value["width"], value["height"])
		self.LoadDefaultData(window, value, parentWindow)

		return True

	## ListBox2
	def LoadElementListBox2(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.LIST_BOX_KEY_LIST):
			return False

		window.SetRowCount(value.get("row_count", 10)) 
		window.SetSize(value["width"], value["height"])
		self.LoadDefaultData(window, value, parentWindow)

		if "item_align" in value:
			window.SetTextCenterAlign(value["item_align"])

		return True
	def LoadElementListBoxEx(self, window, value, parentWindow):

		if False == self.CheckKeyList(value["name"], value, self.LIST_BOX_KEY_LIST):
			return False

		window.SetSize(value["width"], value["height"])
		self.LoadDefaultData(window, value, parentWindow)

		if "itemsize_x" in value and "itemsize_y" in value:
			window.SetItemSize(int(value["itemsize_x"]), int(value["itemsize_y"]))

		if "itemstep" in value:
			window.SetItemStep(int(value["itemstep"]))

		if "viewcount" in value:
			window.SetViewItemCount(int(value["viewcount"]))

		return True

class ReadingWnd(Bar):

	def __init__(self):
		Bar.__init__(self,"TOP_MOST")

		self.__BuildText()
		self.SetSize(80, 19)
		self.Show()

	def __del__(self):
		Bar.__del__(self)

	def __BuildText(self):
		self.text = TextLine()
		self.text.SetParent(self)
		self.text.SetPosition(4, 3)
		self.text.Show()

	def SetText(self, text):
		self.text.SetText(text)

	def SetReadingPosition(self, x, y):
		xPos = x + 2
		yPos = y  - self.GetHeight() - 2
		self.SetPosition(xPos, yPos)

	def SetTextColor(self, color):
		self.text.SetPackedFontColor(color)


def MakeSlotBar(parent, x, y, width, height):
	slotBar = SlotBar()
	slotBar.SetParent(parent)
	slotBar.SetSize(width, height)
	slotBar.SetPosition(x, y)
	slotBar.Show()
	return slotBar

def MakeImageBox(parent, name, x, y):
	image = ImageBox()
	image.SetParent(parent)
	image.LoadImage(name)
	image.SetPosition(x, y)
	image.Show()
	return image

def MakeTextLine(parent):
	textLine = TextLine()
	textLine.SetParent(parent)
	textLine.SetWindowHorizontalAlignCenter()
	textLine.SetWindowVerticalAlignCenter()
	textLine.SetHorizontalAlignCenter()
	textLine.SetVerticalAlignCenter()
	textLine.Show()
	return textLine

def MakeButton(parent, x, y, tooltipText, path, up, over, down):
	button = Button()
	button.SetParent(parent)
	button.SetPosition(x, y)
	button.SetUpVisual(path + up)
	button.SetOverVisual(path + over)
	button.SetDownVisual(path + down)
	button.SetToolTipText(tooltipText)
	button.Show()
	return button

def RenderRoundBox(x, y, width, height, color):
	grp.SetColor(color)
	grp.RenderLine(x+2, y, width-3, 0)
	grp.RenderLine(x+2, y+height, width-3, 0)
	grp.RenderLine(x, y+2, 0, height-4)
	grp.RenderLine(x+width, y+1, 0, height-3)
	grp.RenderLine(x, y+2, 2, -2)
	grp.RenderLine(x, y+height-2, 2, 2)
	grp.RenderLine(x+width-2, y, 2, 2)
	grp.RenderLine(x+width-2, y+height, 2, -2)

def GenerateColor(r, g, b):
	r = float(r) / 255.0
	g = float(g) / 255.0
	b = float(b) / 255.0
	return grp.GenerateColor(r, g, b, 1.0)

def EnablePaste(flag):
	ime.EnablePaste(flag)

def GetHyperlink():
	return wndMgr.GetHyperlink()

RegisterToolTipWindow("TEXT", TextLine)
