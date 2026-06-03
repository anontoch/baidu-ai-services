# 智能图文播报助手

本项目是《人工智能系统管理与应用》课程的大作业1。程序可以读取一张本地图片，调用百度AI开放平台的 OCR 文字识别接口识别图片中的文字，再调用百度语音合成 TTS 接口将文字转换为语音文件，实现“看图说话”的效果。

## 一、项目功能

1. 读取本地图片 `sample_image.png`。
2. 调用百度 OCR 接口识别图片中的文字。
3. 将识别结果保存到 `recognized_text.txt`。
4. 调用百度 TTS 接口生成语音文件。
5. 将语音保存为 `broadcast_result.mp3` 并自动播放。

## 二、文件说明

| 文件名 | 作用 |
|---|---|
| `config.py` | 配置百度 API Key、Secret Key、图片路径和输出文件路径。 |
| `baidu_service.py` | 封装百度 OCR 和 TTS 接口调用代码。 |
| `main.py` | 主程序入口，负责组织完整运行流程。 |
| `sample_image.png` | 待识别的图片，需要自行放入项目文件夹。 |
| `recognized_text.txt` | 程序运行后生成的文字识别结果。 |
| `broadcast_result.mp3` | 程序运行后生成的语音播报文件。 |

## 三、运行前准备

1. 登录百度智能云控制台。
2. 开通并授权以下服务：
   - `文字识别 OCR`
   - `语音合成 TTS`
3. 打开 `config.py` 文件。
4. 将下面两行替换为自己的百度密钥：

```python
API_KEY = "PASTE_YOUR_API_KEY_HERE"
SECRET_KEY = "PASTE_YOUR_SECRET_KEY_HERE"
```

修改示例：

```python
API_KEY = "你的API Key"
SECRET_KEY = "你的Secret Key"
```

5. 将测试图片放入项目文件夹，并命名为：

```text
sample_image.png
```

## 四、运行方法

在项目文件夹中打开终端或 PowerShell，运行：

```powershell
python main.py
```

如果使用 PyCharm，也可以直接运行 `main.py`。

## 五、运行结果

程序运行成功后，控制台会输出图片文字识别结果，并生成两个文件：

```text
recognized_text.txt
broadcast_result.mp3
```

其中：

- `recognized_text.txt` 保存 OCR 识别出的文字。
- `broadcast_result.mp3` 保存语音合成后的音频文件。

## 六、常见问题

### 1. 出现 `No permission to access data`

原因：当前 API Key 没有对应服务的调用权限。

解决方法：

- 如果 OCR 报错，请在百度控制台开通并授权 `文字识别 OCR`。
- 如果 TTS 报错，请在百度控制台开通并授权 `语音合成 TTS`。
- 授权后重新运行程序。

### 2. 找不到图片

请确认图片已经放在项目文件夹中，并命名为：

```text
sample_image.png
```

### 3. 没有生成语音文件

请确认 `语音合成 TTS` 服务已经开通，并且应用已经完成 `应用授权`。

## 七、项目总结

本项目综合使用了 OCR 文字识别和 TTS 语音合成技术，将图片输入、文字识别、结果保存和语音播报连接成一个完整的人工智能应用流程。通过本项目，可以加深对百度AI平台接口调用、Python文件读写、HTTP请求和项目模块化设计的理解。
