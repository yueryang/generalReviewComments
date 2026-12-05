from getpass import getpass
from os import chdir
from os.path import abspath, dirname
from sys import argv, exit
from time import sleep


class Status:
	EXIT_SUCCESS = 0
	EXIT_FAILURE = 1
	EXIT_SOFTWARE = 70
	EXIT_INTERRUPTED = 130

class Node:
	def __init__(self:object, heading:str = "", parent:object|None = None) -> object:
		self.__content, self.__children, self.__heading, self.__parent = "", [], heading if isinstance(heading, str) else "", parent if isinstance(parent, Node) else None
	def addContent(self:object, content:str) -> bool:
		if isinstance(content, str):
			self.__content += content
			return True
		else:
			return False
	@staticmethod
	def __splitHeading(heading:str = "") -> list:
		remainingHeading, headingList = heading.lstrip(" ").lstrip("#").lstrip("\t ") if isinstance(heading, str) else "", []
		while remainingHeading:
			index, length = 0, len(remainingHeading)
			while index < length and '0' <= remainingHeading[index] <= '9':
				index += 1
			if index >= 1:
				headingList.append(int(remainingHeading[:index], base = 10))
				if index < length and '.' == remainingHeading[index]:
					remainingHeading = remainingHeading[index + 1:]
				else:
					headingList.append(remainingHeading[index:])
					break
			else:
				headingList.append(remainingHeading)
				break
		return headingList
	@staticmethod
	def __compareHeading(headingA:str = "", headingB:str = "") -> int:
		headingListA, headingListB = Node.__splitHeading(headingA), Node.__splitHeading(headingB)
		if headingListA and headingListB:
			index, lengthA, lengthB = 0, len(headingListA), len(headingListB)
			while index < lengthA and index < lengthB:
				if isinstance(headingListA[index], int) and isinstance(headingListB[index], int):
					if headingListA[index] == headingListB[index]:
						index += 1
					else:
						return headingListA[index] - headingListB[index]
				elif isinstance(headingListA[index], int):
					return -1
				elif isinstance(headingListB[index], int):
					return 1
				elif headingListA[index] < headingListB[index]:
					return -1
				else:
					return int(headingListA[index] > headingListB[index])
			return lengthA - lengthB
		elif headingListA:
			return -1 if isinstance(headingListA[0], int) else 1
		elif headingListB:
			return 1 if isinstance(headingListB[0], int) else -1
		else:
			return 0
	def addChild(self:object, heading:str = "") -> object:
		child = Node(heading = heading, parent = self)
		if self.__children:
			index, length = 0, len(self.__children)
			while index < length:
				if Node.__compareHeading(self.__children[index].__heading, heading) <= 0:
					index += 1
				else:
					break
			self.__children.insert(index, child)
		else:
			self.__children.append(child)
		return child
	def getParent(self:object) -> object|None:
		return self.__parent
	def __str__(self:object) -> str:
		strippedHeading, strippedContent = self.__heading.strip("\n"), self.__content.strip("\n")
		if strippedHeading and strippedContent:
			return "{0}\n\n{1}\n\n{2}".format(strippedHeading, strippedContent, "".join(str(child) for child in self.__children))
		elif strippedHeading:
			return "{0}\n\n{1}".format(strippedHeading, "".join(str(child) for child in self.__children))
		elif strippedContent:
			return "{0}\n\n{1}".format(strippedContent, "".join(str(child) for child in self.__children))
		else:
			return "".join(str(child) for child in self.__children)

class Arranger:
	__DefaultEncoding = "utf-8"
	def __init__(self:object, inputFilePath:str, outputFilePath:str) -> object:
		self.__inputFilePath, self.__outputFilePath, self.__root = inputFilePath, outputFilePath, None
	@staticmethod
	def __parseBlock(line:str) -> None|tuple:
		if not isinstance(line, str):
			return None
		heading = line.lstrip(" ")
		headingLength = len(heading)
		if len(line) - headingLength > 3 or not heading or heading[0] not in ('#', '`', '~'):
			return None
		headingIndex = 1
		while headingIndex < headingLength and heading[headingIndex] == heading[0]:
			headingIndex += 1
		if '#' == heading[0]:
			if headingIndex <= 6:
				if headingIndex >= headingLength:
					return ('#', headingIndex, '#' * headingIndex)
				elif headingIndex < headingLength and heading[headingIndex] in ('\t', ' '):
					headingText = heading[headingIndex + 1:].lstrip("\t ")
					return ('#', headingIndex, '#' * headingIndex + " " + headingText if headingText else '#' * headingIndex)
				else:
					return None
			else:
				return None
		else: # if heading[0] in ('`', '~'):
			if headingIndex < 3:
				return None
			else:
				index, pure = headingIndex, True
				while index < headingLength: # we have ``heading[index] != heading[0]`` in the first loop
					if '`' == heading[0] and '`' == heading[index]:
						return None
					elif pure and heading[index] not in ('\t', ' '):
						pure = False
					index += 1
				return (heading[0], headingIndex, pure)
	def load(self:object, encoding:str = __DefaultEncoding) -> bool:
		try:
			with open(self.__inputFilePath, "r", encoding = encoding) as f:
				text = f.read()
		except Exception as e:
			print("Failed to load {0} due to {1}. ".format(repr(self.__inputFilePath), repr(e)))
			return False
		self.__root, nodeLevel, blockMarker, blockLength = Node(), 0, None, 0
		node = self.__root
		for line in text.replace("\r\n", "\n").replace("\r", "\n").rstrip("\n").split("\n"):
			block = Arranger.__parseBlock(line)
			if blockMarker is None:
				if block is None:
					node.addContent(line + "\n")
				elif '#' == block[0]:
					if nodeLevel < block[1]:
						while nodeLevel < block[1]:
							node = node.addChild()
							nodeLevel += 1
					else:
						while nodeLevel > block[1]:
							node = node.getParent()
							nodeLevel -= 1
					node = node.getParent().addChild(heading = block[2])
				else:
					blockMarker, blockLength = block[0], block[1]
					node.addContent(line + "\n")
			else:
				if block is not None and block[0] == blockMarker and block[1] >= blockLength and block[2]:
					blockMarker = None
				node.addContent(line + "\n")
		print("Successfully loaded {0}. ".format(repr(self.__inputFilePath)))
		return True
	def dump(self:object, encoding:str = __DefaultEncoding) -> bool:
		try:
			with open(self.__outputFilePath, "w", encoding = encoding) as f:
				f.write(str(self.__root).rstrip("\n") + "\n")
			print("Successfully wrote to {0}. ".format(repr(self.__outputFilePath)))
			return True
		except Exception as e:
			print("Failed to write to {0} due to {1}. ".format(repr(self.__outputFilePath), repr(e)))
			return False


def main() -> int:
	# Bootstrap #
	try:
		chdir(abspath(dirname(__file__)))
	except:
		pass
	
	# Parameters #
	warningTime = 3
	
	# Arranging #
	try:
		argc = len(argv)
		if argc >= 3:
			arranger = Arranger(argv[1], argv[2])
			exitStatus = Status.EXIT_SUCCESS if arranger.load() and arranger.dump() else Status.EXIT_FAILURE
		elif 2 == argc:
			print("This script will process the file in place within {0} second(s). ".format(warningTime))
			sleep(warningTime)
			arranger = Arranger(argv[1], argv[1])
			exitStatus = Status.EXIT_SUCCESS if arranger.load() and arranger.dump() else Status.EXIT_FAILURE
		else:
			print("Nothing to handle. Please use the command line to specify the input and output file paths. ")
			exitStatus = Status.EXIT_FAILURE
	except KeyboardInterrupt:
		print()
		print("The arranging process was interrupted by users. ")
		exitStatus = Status.EXIT_INTERRUPTED
	except BaseException as e:
		print()
		print("The arranging process was interrupted by {0}. ".format(repr(e)))
		exitStatus = Status.EXIT_SOFTWARE
	
	# Exit #
	print("Please press the enter key to exit ({0}). ".format(exitStatus))
	try:
		getpass("")
	except:
		print()
	return exitStatus


if "__main__" == __name__:
	exit(main())