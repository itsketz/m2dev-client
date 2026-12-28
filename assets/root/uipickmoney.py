import wndMgr
import ui
import ime
import app
import chat
import localeInfo
import moneyinput

# [F-17] Bei diesen Titeln ist die Eingabe ein Yang-Betrag (k-Schreibweise, Vorschau). Alle anderen
# Aufrufe (Stapel teilen, Won, Gildenerfahrung, Drachengeist) nehmen wie bisher nur Ziffern.
# So bleibt uiinventory.py unveraendert: es setzt den Titel vor Open().
MONEY_TITLE_KEYS = ("PICK_MONEY_TITLE", "EXCHANGE_MONEY", "GUILD_DEPOSIT", "GUILD_WITHDRAW")

def MoneyErrorText(code):
	# getattr: alter Pack "locale" ohne die neuen Schluessel -> englischer Text statt AttributeError
	if code == moneyinput.ERROR_TOO_LARGE:
		text = getattr(localeInfo, "MONEY_INPUT_TOO_LARGE", "The amount can be at most %s.")
		return text % localeInfo.NumberToMoneyString(moneyinput.MONEY_MAX)
	return getattr(localeInfo, "MONEY_INPUT_INVALID", "Invalid amount. Examples: 5000, 10k, 1.5kk, 1kkk")

class PickMoneyDialog(ui.ScriptWindow):
	def __init__(self):
		ui.ScriptWindow.__init__(self)

		self.unitValue = 1
		self.maxValue = 0
		self.eventAccept = 0
		self.isMoney = False
		self.inputLength = 6	# wie input_limit im uiscript

	def __del__(self):
		ui.ScriptWindow.__del__(self)

	def LoadDialog(self):
		try:
			pyScrLoader = ui.PythonScriptLoader()
			pyScrLoader.LoadScriptFile(self, "UIScript/PickMoneyDialog.py")
		except:
			import exception
			exception.Abort("MoneyDialog.LoadDialog.LoadScript")

		try:
			self.board = self.GetChild("board")
			self.maxValueTextLine = self.GetChild("max_value")
			self.pickValueEditLine = self.GetChild("money_value")
			self.acceptButton = self.GetChild("accept_button")
			self.cancelButton = self.GetChild("cancel_button")
			self.moneySlot = self.GetChild("money_slot")
			self.previewTextLine = self.GetChild("preview")
		except:
			import exception
			exception.Abort("MoneyDialog.LoadDialog.BindObject")

		self.pickValueEditLine.SetReturnEvent(ui.__mem_func__(self.OnAccept))
		self.pickValueEditLine.SetEscapeEvent(ui.__mem_func__(self.Close))
		self.acceptButton.SetEvent(ui.__mem_func__(self.OnAccept))
		self.cancelButton.SetEvent(ui.__mem_func__(self.Close))
		self.board.SetCloseEvent(ui.__mem_func__(self.Close))
		self.pickValueEditLine.OnIMEUpdate = ui.__mem_func__(self.__OnValueUpdate)

	def Destroy(self):
		self.ClearDictionary()
		self.eventAccept = 0
		self.maxValue = 0
		self.pickValueEditLine = 0		
		self.acceptButton = 0
		self.cancelButton = 0
		self.board = None
		self.moneySlot = None
		self.previewTextLine = None

	def SetTitleName(self, text):
		self.board.SetTitleName(text)
		self.isMoney = text in [getattr(localeInfo, key, None) for key in MONEY_TITLE_KEYS]

	def SetAcceptEvent(self, event):
		self.eventAccept = event

	def SetMax(self, max):
		self.inputLength = max
		self.__ApplyMaxLength()

	def __ApplyMaxLength(self):
		# [F-17] Yang: die Zeichenzahl begrenzt den Betrag nicht mehr (maxValue tut das in OnAccept)
		if self.isMoney:
			self.pickValueEditLine.SetMax(moneyinput.INPUT_MAX_CHARS)
		else:
			self.pickValueEditLine.SetMax(self.inputLength)

	def __ApplyLayout(self):
		# Stapel/Won: wie bisher 170x90. Yang: breiteres Feld, Bestand und Vorschau darunter.
		(width, height, slotWidth, buttonY) = (170, 90, 61, 58)
		(maxX, maxY) = (63, 3)
		if self.isMoney:
			(width, height, slotWidth, buttonY) = (200, 119, 160, 87)
			(maxX, maxY) = (3, 21)

		# [C-DESIGN-j] zu langer Titel (z. B. "Drachengeist aufladen"): breiter, Feld und Knoepfe bleiben mittig
		self.board.SetSize(width, height)
		extra = self.board.GetTitleShortfall()
		if extra > 0:
			width += extra
			if not app.IsRTL():
				(sx, sy) = self.moneySlot.GetLocalPosition()
				self.moneySlot.SetPosition(20 + extra // 2, sy)
			else:
				self.board.SetPosition(width, 0)
		elif not app.IsRTL():
			(sx, sy) = self.moneySlot.GetLocalPosition()
			self.moneySlot.SetPosition(20, sy)
		self.SetSize(width, height)
		self.board.SetSize(width, height)
		self.moneySlot.SetSize(slotWidth, 18)
		self.pickValueEditLine.SetSize(slotWidth - (6 if self.isMoney else 1), 18)
		self.maxValueTextLine.SetPosition(maxX, maxY)
		self.previewTextLine.SetText("")
		self.acceptButton.SetPosition(width // 2 - 66, buttonY)
		self.cancelButton.SetPosition(width // 2 + 5, buttonY)
		self.UpdateRect()

	def Open(self, maxValue, unitValue = 1):
		# [F-17] Fokus loesen, damit SetFocus() unten den Ziffern-/Textmodus neu setzt
		if self.pickValueEditLine.IsFocus():
			self.pickValueEditLine.KillFocus()
		self.pickValueEditLine.numberMode = not self.isMoney
		self.__ApplyLayout()

		width = self.GetWidth()
		(mouseX, mouseY) = wndMgr.GetMousePosition()

		if mouseX + width/2 > wndMgr.GetScreenWidth():
			xPos = wndMgr.GetScreenWidth() - width
		elif mouseX - width/2 < 0:
			xPos = 0
		else:
			xPos = mouseX - width/2

		self.SetPosition(xPos, mouseY - self.GetHeight() - 20)

		maxText = moneyinput.FormatNumber(maxValue) if self.isMoney else str(maxValue)
		if app.IsRTL():
			self.maxValueTextLine.SetText("/" + maxText)
		else:
			self.maxValueTextLine.SetText(" / " + maxText)

		self.pickValueEditLine.SetText(str(unitValue))
		self.pickValueEditLine.SetFocus()

		ime.SetCursorPosition(1)

		self.unitValue = unitValue
		self.maxValue = maxValue
		self.__ApplyMaxLength()
		self.__UpdatePreview()
		self.Show()
		self.SetTop()

	def Close(self):
		self.pickValueEditLine.KillFocus()
		self.Hide()

	def __OnValueUpdate(self):
		ui.EditLine.OnIMEUpdate(self.pickValueEditLine)
		self.__UpdatePreview()

	def __UpdatePreview(self):
		if not self.isMoney:
			return

		try:
			money = moneyinput.ParseMoney(self.pickValueEditLine.GetText())
		except moneyinput.MoneyInputError as error:
			self.previewTextLine.SetPackedFontColor(0xffff6060)
			self.previewTextLine.SetText("" if error.code == moneyinput.ERROR_EMPTY else "= ?")
			return

		# mehr als vorhanden: wie bisher wird auf den Bestand gekuerzt, das zeigt die Vorschau an
		suffix = " (max.)" if money > self.maxValue else ""
		self.previewTextLine.SetPackedFontColor(0xffa0a0a0)
		self.previewTextLine.SetText("= " + localeInfo.NumberToMoneyString(min(money, self.maxValue)) + suffix)

	def OnAccept(self):

		text = self.pickValueEditLine.GetText()
		money = 0

		if self.isMoney:
			try:
				money = moneyinput.ParseMoney(text)
			except moneyinput.MoneyInputError as error:
				if error.code != moneyinput.ERROR_EMPTY:
					# Dialog bleibt offen, damit die Eingabe korrigiert werden kann
					chat.AppendChat(chat.CHAT_TYPE_INFO, MoneyErrorText(error.code))
					return
		elif text.isdigit():
			money = int(text)

		money = min(money, self.maxValue)

		if money > 0:
			if self.eventAccept:
				self.eventAccept(money)

		self.Close()
