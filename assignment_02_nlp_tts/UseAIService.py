import os
import sys

from AIService import AIService, format_keyword_result, format_lexer_result
from config import API_KEY, ARTICLE_PATH, AUDIO_OUTPUT_PATH, RESULT_PATH, SECRET_KEY


def read_article(path):
    with open(path, "r", encoding="utf-8") as file:
        return file.read().strip()


def save_result(original_text, lexer_text, keyword_text):
    content = [
        "智能文本分析与语音播报助手运行结果",
        "=" * 40,
        "",
        "一、原始文本",
        original_text,
        "",
        "二、词法分析结果",
        lexer_text,
        "",
        "三、关键词提取结果",
        keyword_text,
        "",
    ]

    with open(RESULT_PATH, "w", encoding="utf-8") as file:
        file.write("\n".join(content))


def play_audio(audio_path):
    if os.path.exists(audio_path):
        os.startfile(audio_path)
    else:
        print("Audio file was not found.")


def main():
    if API_KEY == "" or SECRET_KEY == "":
        print("Please fill in your API Key and Secret Key in config.py first.")
        return

    if not os.path.exists(ARTICLE_PATH):
        print(f"Article file not found: {ARTICLE_PATH}")
        return

    service = AIService(API_KEY, SECRET_KEY)
    article = read_article(ARTICLE_PATH)

    print("Original Text:")
    print(article)

    print("\nCalling Baidu NLP lexer API...")
    lexer_items = service.lexical_analysis(article)
    lexer_text = format_lexer_result(lexer_items)
    print("\nLexer Result:")
    print(lexer_text)


    print("\nCalling Baidu NLP keyword API...")
    keyword_items = service.extract_keywords("人工智能文本分析", article)
    keyword_text = format_keyword_result(keyword_items)
    print("\nKeyword Result:")
    print(keyword_text)

    save_result(article, lexer_text, keyword_text)
    print(f"\nResult saved to: {RESULT_PATH}")

    broadcast_text = (
        "本次分析结果播报："
        + "原文本为："
        + article
        + "。分词结果为："
        + lexer_text
        + "。关键词为："
        + keyword_text
    )

    print("Calling Baidu TTS and generating MP3...")
    try:
        service.text_to_speech(broadcast_text, AUDIO_OUTPUT_PATH)
        print(f"Audio result saved to: {AUDIO_OUTPUT_PATH}")
        play_audio(AUDIO_OUTPUT_PATH)
    except RuntimeError as error:
        print("TTS failed, but the text analysis result was saved successfully.")
        print("Please enable and authorize Baidu 语音合成 TTS if you need the MP3 file.")
        print(error)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
