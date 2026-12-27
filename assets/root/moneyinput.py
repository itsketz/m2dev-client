# [F-17] Yang-Eingabe mit k-Schreibweise (1k = 1.000, 1kk = 1.000.000, 1kkk = 1.000.000.000).
# Reines Python ohne Client-Module, damit die Regeln ausserhalb des Clients testbar sind.
#
# Regeln:
# - ohne k: nur Ziffern ("1000000") oder Dreiergruppen mit einem einheitlichen Trennzeichen
#   "." "," oder Leerzeichen ("1.000.000", "1 000 000"). "1.5" ist ungueltig.
# - mit k (k, kk, kkk, ...; Gross/klein egal): jedes k ist x1000. Ein einzelnes "." oder ","
#   ist dann das Dezimalzeichen ("1.5k" = 1500, "2,5kk" = 2500000).
#   Mehrdeutig und deshalb ungueltig: genau drei Nachkommastellen nach 1-3 Ziffern ohne
#   fuehrende 0 ("1.000k" koennte 1.000 x k oder 1 x k heissen).
# - das Ergebnis ist eine ganze Zahl 0 .. MONEY_MAX.
import re

GOLD_MAX = 2000000000			# wie Server (src/common/length.h): Yang bleibt darunter
MONEY_MAX = GOLD_MAX - 1
INPUT_MAX_CHARS = 16			# reicht fuer "1 999 999 999"

ERROR_EMPTY = "EMPTY"
ERROR_INVALID = "INVALID"
ERROR_TOO_LARGE = "TOO_LARGE"

_INPUT = re.compile(r"([0-9., ]*?) ?(k*)\Z")
_PLAIN = re.compile(r"[0-9]+\Z")
_GROUPED = re.compile(r"[0-9]{1,3}([., ])[0-9]{3}(?:\1[0-9]{3})*\Z")
_DECIMAL = re.compile(r"([0-9]+)[.,]([0-9]+)\Z")

class MoneyInputError(ValueError):
	def __init__(self, code):
		ValueError.__init__(self, code)
		self.code = code

def ParseMoney(text):
	text = re.sub(r"\s+", " ", text or "").strip().lower()
	if not text:
		raise MoneyInputError(ERROR_EMPTY)

	match = _INPUT.match(text)
	if not match:
		raise MoneyInputError(ERROR_INVALID)

	number, suffix = match.group(1), match.group(2)
	decimals = ""

	if _PLAIN.match(number):
		digits = number
	else:
		grouped = _GROUPED.match(number)
		decimal = _DECIMAL.match(number) if suffix else None

		# mit k ist eine einzelne "."/","-Gruppe ein Dezimalbruch, keine Tausendergruppe
		if decimal:
			digits, decimals = decimal.group(1), decimal.group(2)
			if len(decimals) == 3 and len(digits) <= 3 and not digits.startswith("0"):
				raise MoneyInputError(ERROR_INVALID)
		elif grouped:
			digits = number.replace(grouped.group(1), "")
		else:
			raise MoneyInputError(ERROR_INVALID)

	value, rest = divmod(int(digits + decimals) * 1000 ** len(suffix), 10 ** len(decimals))
	if rest:
		raise MoneyInputError(ERROR_INVALID)

	if value > MONEY_MAX:
		raise MoneyInputError(ERROR_TOO_LARGE)

	return value

def FormatNumber(value):
	return "{:,}".format(value).replace(",", ".")
