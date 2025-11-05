from wordcloud_utils import read_text_file, load_stopwords, clean_text, create_wordcloud
import os

def main():
    print("=== Генератор облака слов ===")
    print("1 - Использовать пример текста")
    print("2 - Указать свой файл")
    
    choice = input("Выберите опцию (1 или 2): ").strip()
    
    if choice == '1':
        text_file = 'examples/sample_text.txt'
        stopwords_file = 'examples/stopwords_ru.txt'
    elif choice == '2':
        text_file = input("Введите путь к файлу с текстом: ").strip()
        stopwords_file = 'examples/stopwords_ru.txt'
    else:
        print("Неверный выбор!")
        return
    
    text = read_text_file(text_file)
    if not text:
        print("Текст не загружен!")
        return
    
    stopwords = load_stopwords(stopwords_file)
    word_freq = clean_text(text, stopwords)
    
    print(f"Найдено уникальных слов: {len(word_freq)}")
    create_wordcloud(word_freq, 'my_wordcloud.png')

if __name__ == "__main__":
    main()
