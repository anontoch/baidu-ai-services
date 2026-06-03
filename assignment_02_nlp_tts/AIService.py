import json
import urllib.parse
import urllib.request


class AIService:
    """Call Baidu NLP and text-to-speech APIs."""

    TOKEN_URL = "https://aip.baidubce.com/oauth/2.0/token"
    LEXER_URL = "https://aip.baidubce.com/rpc/2.0/nlp/v1/lexer"
    KEYWORD_URL = "https://aip.baidubce.com/rpc/2.0/nlp/v1/keyword"
    TTS_URL = "https://tsn.baidu.com/text2audio"

    def __init__(self, api_key, secret_key):
        self.api_key = api_key
        self.secret_key = secret_key
        self.access_token = self.get_access_token()

    def get_access_token(self):
        """Get Baidu access token by API Key and Secret Key."""
        params = {
            "grant_type": "client_credentials",
            "client_id": self.api_key,
            "client_secret": self.secret_key,
        }
        url = self.TOKEN_URL + "?" + urllib.parse.urlencode(params)

        with urllib.request.urlopen(url, timeout=20) as response:
            result = json.loads(response.read().decode("utf-8"))

        if "access_token" not in result:
            raise RuntimeError(f"Failed to get access token: {result}")

        return result["access_token"]

    def lexical_analysis(self, text):
        """Use Baidu NLP lexer API to split words and get part-of-speech tags."""
        result = self._post_json(self.LEXER_URL, {"text": text})

        if "items" not in result:
            raise RuntimeError(f"Lexer request failed: {result}")

        return result["items"]

    def extract_keywords(self, title, content):
        """Use Baidu NLP keyword API to extract important keywords."""
        result = self._post_json(
            self.KEYWORD_URL,
            {
                "title": title,
                "content": content,
            },
        )

        if "items" not in result:
            raise RuntimeError(f"Keyword request failed: {result}")

        return result["items"]

    def text_to_speech(self, text, output_path):
        """Convert text to MP3 speech by Baidu TTS."""
        params = {
            "tex": text,
            "tok": self.access_token,
            "cuid": "course_project_homework_2",
            "ctp": 1,
            "lan": "zh",
            "spd": 5,
            "pit": 5,
            "vol": 5,
            "per": 0,
            "aue": 3,
        }

        data = urllib.parse.urlencode(params).encode("utf-8")
        request = urllib.request.Request(self.TTS_URL, data=data, method="POST")

        with urllib.request.urlopen(request, timeout=30) as response:
            content_type = response.headers.get("Content-Type", "")
            audio_data = response.read()

        if "audio" not in content_type:
            error_message = audio_data.decode("utf-8", errors="ignore")
            raise RuntimeError(f"TTS request failed: {error_message}")

        with open(output_path, "wb") as audio_file:
            audio_file.write(audio_data)

    def _post_json(self, api_url, data):
        url = api_url + "?access_token=" + self.access_token
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")

        request = urllib.request.Request(
            url,
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode("utf-8"))


def format_lexer_result(items):
    """Format lexer result for console display and result.txt."""
    words = []
    for item in items:
        word = item.get("item", "")
        pos = item.get("pos", "")
        if word:
            words.append(f"{word}/{pos}")
    return "  ".join(words)


def format_keyword_result(items):
    """Format keyword result for console display and result.txt."""
    lines = []
    for item in items:
        word = item.get("tag") or item.get("word") or item.get("item") or ""
        score = item.get("score", item.get("weight", ""))
        if word:
            lines.append(f"{word}: {score}")
    return "\n".join(lines)
