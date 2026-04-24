import fitz  # PyMuPDF
from openai import OpenAI
from fpdf import FPDF
import os

def extract_text_from_pdf(pdf_path):
    """從 PDF 中提取所有文字"""
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def analyze_document_with_llm(user_text, guidelines, api_key):
    """將文本送交 LLM 分析並取得建議"""
    client = OpenAI(api_key=api_key)

    # 系統提示詞：定義 AI 的角色
    system_prompt = f"你是一個專業的文件審查系統。你的任務是根據以下標準分析使用者的文件：\n{guidelines}"

    # 使用者提示詞：提供實際的內容
    user_prompt = f"請分析以下文件內容，並條列式產出改進建議、需要補充的地方，以及具體修改範例：\n\n{user_text}"

    response = client.chat.completions.create(
        model="gpt-4o-mini",  # 或其他模型
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.3  # 降低隨機性，讓分析更嚴謹
    )

    return response.choices[0].message.content

def create_analysis_report_pdf(report_text, output_filename):
    """將純文字報告轉換為 PDF"""
    pdf = FPDF()
    pdf.add_page()

    # 注意：如果你的報告有中文，必須載入支援中文的字型
    # 假設字型檔案存在
    font_path = "NotoSansTC-Regular.ttf"
    if os.path.exists(font_path):
        pdf.add_font("NotoSansTC", "", font_path, uni=True)
        pdf.set_font("NotoSansTC", size=12)
    else:
        pdf.set_font("Arial", size=12)  # 備用字型

    pdf.cell(200, 10, txt="文件分析與改進報告", ln=True, align='C')
    pdf.ln(10)  # 換行

    # 寫入 AI 產出的分析內容 (支援多行自動換行)
    pdf.multi_cell(0, 8, txt=report_text)

    pdf.output(output_filename)

def main():
    # 請使用者輸入 PDF 檔案路徑
    pdf_path = input("請輸入要分析的 PDF 檔案路徑：")

    if not os.path.exists(pdf_path):
        print("檔案不存在！")
        return

    # 提取文字
    user_doc_text = extract_text_from_pdf(pdf_path)
    print("已提取 PDF 文字。")

    # 評分標準（可以從檔案讀取或寫死）
    evaluation_guidelines = """
請根據以下標準檢查文件：
1. 格式是否符合規定？
2. 內容是否缺少關鍵數據支援？
3. 語氣是否專業？
請具體指出哪一段需要修改，並給出修改建議。
"""

    # 請使用者輸入 API Key
    api_key = input("請輸入您的 OpenAI API Key：")

    # 呼叫 LLM 分析
    analysis_result = analyze_document_with_llm(user_doc_text, evaluation_guidelines, api_key)
    print("AI 分析完成。")

    # 生成 PDF 報告
    output_filename = "Analysis_Report.pdf"
    create_analysis_report_pdf(analysis_result, output_filename)
    print(f"✅ 分析報告已成功產出：{output_filename}")

if __name__ == "__main__":
    main()