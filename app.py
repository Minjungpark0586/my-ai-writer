from flask import Flask, request, jsonify
import openai
import os

app = Flask(__name__)

# 환경변수에서 API 키를 가져옵니다.
openai.api_key = os.getenv("OPENAI_API_KEY")

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    keyword = data.get('keyword', '기본 주제')
    
    try:
        # AI에게 글 작성을 요청하는 부분입니다.
        response = openai.chat.completions.create(
            model="gpt-4o", # 2026년 기준 최신 모델 사용
            messages=[
                {"role": "system", "content": "너는 전문 블로거야. HTML 형식으로 친절하고 가독성 좋게 글을 써줘."},
                {"role": "user", "content": f"'{keyword}'에 대한 블로그 포스팅을 제목, 소제목, 본문 순서로 작성해줘."}
            ]
        )
        content = response.choices[0].message.content
        return jsonify({"result": "success", "content": content})
    except Exception as e:
        return jsonify({"result": "error", "message": str(e)})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))
