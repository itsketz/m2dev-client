# [F-05b] Registrierung im Client: Fenster "Konto erstellen" im Login-Bildschirm.
#
# Ablauf: LoginWindow (intrologin.py) oeffnet das Fenster ueber den Knopf "Registrieren" (erst nach
# der Serverwahl, dann ist die Auth-Adresse bekannt). Eingaben werden hier vorab mit denselben Regeln
# wie im Server geprueft (src/common/account_rules.h), dann net.ConnectToAccountServerForRegister:
# eigene Verbindung zur Auth, nach dem Schluesseltausch (verschluesselt) CG::ACCOUNT_REGISTER.
# Antwort ueber LoginWindow.OnRegisterResult -> RegisterWindow.OnResult (Ergebniscode, Loeschcode).
# Texte: locale_game.txt REGISTER_* (alle Sprach-Sets), LOGIN_FAILURE_UNCONFIRMED.

import ui
import net
import localeInfo

# Regeln wie der Server (account_rules.h)
LOGIN_MIN_LEN = 4
LOGIN_MAX_LEN = 16
PASSWORD_MIN_LEN = 8
PASSWORD_MAX_LEN = 16	# Login sendet hoechstens 16 Zeichen (PASS_MAX_NUM)
EMAIL_MIN_LEN = 6
EMAIL_MAX_LEN = 64

RESULT_WAIT_SECONDS = 30.0

# Ergebniscodes (Server EAccountRegisterResult)
RESULT_OK = 0
RESULT_OK_NO_CONFIRM = 1
RESULT_DISABLED = 2
RESULT_INVALID_LOGIN = 3
RESULT_INVALID_PASSWORD = 4
RESULT_INVALID_EMAIL = 5
RESULT_LOGIN_TAKEN = 6
RESULT_EMAIL_TAKEN = 7
RESULT_RATE_LIMIT = 8
RESULT_BUSY = 9
RESULT_ERROR = 10
RESULT_CONNECTION_LOST = -1

_LOWER_ALNUM = "abcdefghijklmnopqrstuvwxyz0123456789"
_EMAIL_LOCAL = _LOWER_ALNUM + "._%+-"
_EMAIL_DOMAIN = _LOWER_ALNUM + "-"


def NormalizeLogin(text):
	"""Kontoname klein; None = ungueltig"""
	login = text.lower()
	if len(login) < LOGIN_MIN_LEN or len(login) > LOGIN_MAX_LEN:
		return None
	for c in login:
		if c not in _LOWER_ALNUM:
			return None
	return login


def IsValidPassword(password, login):
	if len(password) < PASSWORD_MIN_LEN or len(password) > PASSWORD_MAX_LEN:
		return False
	hasLetter = False
	hasDigit = False
	for c in password:
		o = ord(c)
		if o < 0x20 or o > 0x7E:
			return False
		if c.isalpha():
			hasLetter = True
		elif c.isdigit():
			hasDigit = True
	if not hasLetter or not hasDigit:
		return False
	if login and login in password.lower():
		return False
	return True


def NormalizeEmail(text):
	"""E-Mail trim + klein; None = ungueltig"""
	email = text.strip(" \t").lower()
	if len(email) < EMAIL_MIN_LEN or len(email) > EMAIL_MAX_LEN:
		return None
	if email.count("@") != 1:
		return None
	local, domain = email.split("@")
	if not local or len(local) > 64 or not domain:
		return None
	for c in local:
		if c not in _EMAIL_LOCAL:
			return None
	if local[0] == "." or local[-1] == "." or ".." in local:
		return None
	labels = domain.split(".")
	if len(labels) < 2:
		return None
	for label in labels:
		if len(label) < 1 or len(label) > 63:
			return None
		if label[0] == "-" or label[-1] == "-":
			return None
		for c in label:
			if c not in _EMAIL_DOMAIN:
				return None
	tld = labels[-1]
	if len(tld) < 2:
		return None
	for c in tld:
		if c < "a" or c > "z":
			return None
	return email


class RegisterWindow(ui.ScriptWindow):

	def __init__(self, stream, popupFunc):
		ui.ScriptWindow.__init__(self)
		self.stream = stream
		self.popupFunc = popupFunc	# LoginWindow.PopupNotifyMessage(msg, func)
		self.isWaiting = False
		self.waitEndTime = 0.0
		self.eventRegistered = None
		self.__LoadWindow()

	def __del__(self):
		ui.ScriptWindow.__del__(self)

	def __LoadWindow(self):
		try:
			pyScrLoader = ui.PythonScriptLoader()
			pyScrLoader.LoadScriptFile(self, "uiscript/registerwindow.py")
		except:
			import exception
			exception.Abort("RegisterWindow.__LoadWindow.LoadScript")

		try:
			GetObject = self.GetChild
			self.board = GetObject("Board")
			self.loginEdit = GetObject("LoginValue")
			self.passwordEdit = GetObject("PasswordValue")
			self.password2Edit = GetObject("Password2Value")
			self.emailEdit = GetObject("EmailValue")
			self.acceptButton = GetObject("AcceptButton")
			self.cancelButton = GetObject("CancelButton")

			self.board.SetTitleName(localeInfo.REGISTER_TITLE)
			self.board.SetCloseEvent(ui.__mem_func__(self.Close))
			GetObject("Login_Text").SetText(localeInfo.REGISTER_LOGIN)
			GetObject("Password_Text").SetText(localeInfo.REGISTER_PASSWORD)
			GetObject("Password2_Text").SetText(localeInfo.REGISTER_PASSWORD2)
			GetObject("Email_Text").SetText(localeInfo.REGISTER_EMAIL)
			GetObject("Hint_Text").SetText(localeInfo.REGISTER_HINT_LOGIN)
			GetObject("Hint2_Text").SetText(localeInfo.REGISTER_HINT_PASSWORD)
			self.acceptButton.SetText(localeInfo.REGISTER_SUBMIT)
			self.cancelButton.SetText(localeInfo.REGISTER_CANCEL)
		except:
			import exception
			exception.Abort("RegisterWindow.__LoadWindow.BindObject")

		self.acceptButton.SetEvent(ui.__mem_func__(self.__OnClickAccept))
		self.cancelButton.SetEvent(ui.__mem_func__(self.Close))

		self.loginEdit.SetReturnEvent(ui.__mem_func__(self.passwordEdit.SetFocus))
		self.loginEdit.SetTabEvent(ui.__mem_func__(self.passwordEdit.SetFocus))
		self.passwordEdit.SetReturnEvent(ui.__mem_func__(self.password2Edit.SetFocus))
		self.passwordEdit.SetTabEvent(ui.__mem_func__(self.password2Edit.SetFocus))
		self.password2Edit.SetReturnEvent(ui.__mem_func__(self.emailEdit.SetFocus))
		self.password2Edit.SetTabEvent(ui.__mem_func__(self.emailEdit.SetFocus))
		self.emailEdit.SetReturnEvent(ui.__mem_func__(self.__OnClickAccept))
		self.emailEdit.SetTabEvent(ui.__mem_func__(self.loginEdit.SetFocus))
		self.passwordEdit.SetSecretMode(1)
		self.password2Edit.SetSecretMode(1)

	def Destroy(self):
		self.__ClearPasswords()
		self.loginEdit.SetReturnEvent(0)
		self.loginEdit.SetTabEvent(0)
		self.passwordEdit.SetReturnEvent(0)
		self.passwordEdit.SetTabEvent(0)
		self.password2Edit.SetReturnEvent(0)
		self.password2Edit.SetTabEvent(0)
		self.emailEdit.SetReturnEvent(0)
		self.emailEdit.SetTabEvent(0)
		self.ClearDictionary()
		self.stream = None
		self.popupFunc = None
		self.eventRegistered = None

	def SetRegisteredEvent(self, event):
		"""event(login) nach erfolgreicher Registrierung (Login-Feld fuellen)"""
		self.eventRegistered = event

	def Open(self):
		self.isWaiting = False
		self.SetCenterPosition()
		self.SetTop()
		self.Show()
		self.loginEdit.SetFocus()

	def Close(self):
		if self.isWaiting:
			return True
		self.__ClearPasswords()
		self.KillFocus()
		self.Hide()
		return True

	def OnPressEscapeKey(self):
		return self.Close()

	def IsWaiting(self):
		return self.isWaiting

	def __ClearPasswords(self):
		self.passwordEdit.SetText("")
		self.password2Edit.SetText("")

	def __Popup(self, msg, focusEdit=None):
		def __Focus():
			if focusEdit and self.IsShow():
				focusEdit.SetFocus()
		if self.popupFunc:
			self.popupFunc(msg, __Focus)

	def __OnClickAccept(self):
		if self.isWaiting:
			return

		login = NormalizeLogin(self.loginEdit.GetText())
		if login is None:
			self.__Popup(localeInfo.REGISTER_ERR_LOGIN, self.loginEdit)
			return

		password = self.passwordEdit.GetText()
		if not IsValidPassword(password, login):
			self.__Popup(localeInfo.REGISTER_ERR_PASSWORD, self.passwordEdit)
			return

		if password != self.password2Edit.GetText():
			self.password2Edit.SetText("")
			self.__Popup(localeInfo.REGISTER_ERR_PASSWORD_MISMATCH, self.password2Edit)
			return

		email = NormalizeEmail(self.emailEdit.GetText())
		if email is None:
			self.__Popup(localeInfo.REGISTER_ERR_EMAIL, self.emailEdit)
			return

		accountAddr = getattr(self.stream, "account_addr", 0)
		accountPort = getattr(self.stream, "account_port", 0)
		if not accountAddr or not accountPort:
			self.__Popup(localeInfo.REGISTER_NO_SERVER)
			return

		if not hasattr(net, "ConnectToAccountServerForRegister"):
			# Root-Pack neuer als die Programmdatei
			self.__Popup(localeInfo.REGISTER_ERR_ERROR)
			return

		self.isWaiting = True
		import app
		self.waitEndTime = app.GetTime() + RESULT_WAIT_SECONDS
		self.stream.popupWindow.Close()
		self.stream.popupWindow.Open(localeInfo.REGISTER_PROCESSING, 0, localeInfo.UI_CANCEL)
		net.ConnectToAccountServerForRegister(accountAddr, accountPort, login, password, email)

	def OnUpdate(self):
		if self.isWaiting:
			import app
			if app.GetTime() > self.waitEndTime:
				self.OnResult(RESULT_CONNECTION_LOST, 0)

	def OnConnectFailure(self):
		if not self.isWaiting:
			return False
		self.isWaiting = False
		self.__Popup(localeInfo.LOGIN_CONNECT_FAILURE)
		return True

	def OnResult(self, result, deleteCode):
		if not self.isWaiting:
			return
		self.isWaiting = False

		if result == RESULT_OK or result == RESULT_OK_NO_CONFIRM:
			login = NormalizeLogin(self.loginEdit.GetText()) or ""
			code = "%07d" % deleteCode
			msg = localeInfo.REGISTER_OK_CONFIRM if result == RESULT_OK else localeInfo.REGISTER_OK
			self.__ClearPasswords()
			self.emailEdit.SetText("")
			self.Hide()
			if self.eventRegistered:
				self.eventRegistered(login)
			if self.popupFunc:
				self.popupFunc(msg.replace("%s", code))
			return

		messages = {
			RESULT_DISABLED: (localeInfo.REGISTER_ERR_DISABLED, None),
			RESULT_INVALID_LOGIN: (localeInfo.REGISTER_ERR_LOGIN, self.loginEdit),
			RESULT_INVALID_PASSWORD: (localeInfo.REGISTER_ERR_PASSWORD, self.passwordEdit),
			RESULT_INVALID_EMAIL: (localeInfo.REGISTER_ERR_EMAIL, self.emailEdit),
			RESULT_LOGIN_TAKEN: (localeInfo.REGISTER_ERR_LOGIN_TAKEN, self.loginEdit),
			RESULT_EMAIL_TAKEN: (localeInfo.REGISTER_ERR_EMAIL_TAKEN, self.emailEdit),
			RESULT_RATE_LIMIT: (localeInfo.REGISTER_ERR_RATE_LIMIT, None),
			RESULT_BUSY: (localeInfo.REGISTER_ERR_BUSY, None),
			RESULT_CONNECTION_LOST: (localeInfo.REGISTER_ERR_CONNECTION, None),
		}
		msg, focusEdit = messages.get(result, (localeInfo.REGISTER_ERR_ERROR, None))
		self.__Popup(msg, focusEdit)
