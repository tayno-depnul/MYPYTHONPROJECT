# импортируем бибилиотеку нлтк, нужный нам корпус и 2 необходимые для задания ф-ции
import nltk
from nltk.corpus import gutenberg
from nltk import pos_tag, RegexpParser

# скачиваем необходимые нам ресурсы
nltk.download('gutenberg')
nltk.download('averaged_perceptron_tagger_eng')  # скачиваем англоязычную модель для pos_tag 

# загружаем нужные предложения (3-7)
sentences = gutenberg.sents('chesterton-brown.txt')[3:8]

# создаем парсер с грамматикой 
parser = RegexpParser("NP: {<DT>?<JJ>*<NN.*>+}")

# обрабатываем каждое предложение
for sent in sentences:
    tagged_sent = pos_tag(sent)
    tree = parser.parse(tagged_sent)  # передаем размеченные предложения парсеру, он ищет последовательности, подходящие под правило, и строит дерево разбора

    # находим и выводим именные группы
    for subtree in tree.subtrees(filter=lambda t: t.label() == "NP"):
        phrase = " ".join(word for word, tag in subtree.leaves())
        print("Найденная именная группа:", phrase)