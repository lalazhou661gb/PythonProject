# PythonProject

這是一個PDF文件分析工具，使用AI進行比對分析並輸出報告。

## 功能

- 讀取PDF文件並提取文字
- 使用OpenAI API進行AI分析
- 生成PDF格式的分析報告

## 安裝依賴

```bash
pip install PyMuPDF fpdf2 openai
```

## 下載中文字型

為了支援中文PDF輸出，請下載字型檔案：

```bash
wget -O NotoSansTC-Regular.ttf https://github.com/googlefonts/noto-cjk/raw/main/Sans/OTF/TraditionalChinese/NotoSansCJKtc-Regular.otf
```

## 使用方法

1. 將要分析的PDF檔案放在專案目錄中
2. 運行程式：

```bash
python main.py
```

3. 輸入PDF檔案路徑和您的OpenAI API Key
4. 程式會生成`Analysis_Report.pdf`分析報告

## 注意事項

- 需要有效的OpenAI API Key
- 確保PDF檔案路徑正確
- 字型檔案必須存在才能正確顯示中文

## 打包成.exe

使用PyInstaller打包：

```bash
pip install pyinstaller
pyinstaller --onefile --add-data "NotoSansTC-Regular.ttf;." main.py
```

這會生成`dist/main.exe`檔案。