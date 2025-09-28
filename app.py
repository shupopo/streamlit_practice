import streamlit as st
import openai
import os
import logging
from typing import Optional
from dotenv import load_dotenv

# .envファイルから環境変数を読み込み
load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def initialize_openai_client() -> Optional[openai.OpenAI]:
    """OpenAIクライアントを初期化する"""
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        return None
    return openai.OpenAI(api_key=api_key)

def call_openai_api(client: openai.OpenAI, prompt: str, model: str, temperature: float) -> tuple[str, bool]:
    """OpenAI APIを呼び出し、レスポンスまたはエラーメッセージを返す"""
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=temperature,
            max_tokens=1500,
            timeout=30
        )
        return response.choices[0].message.content, True
    except openai.RateLimitError:
        logger.error("OpenAI API rate limit exceeded")
        return "APIの利用制限に達しました。しばらくして再実行してください。", False
    except openai.APIError as e:
        logger.error(f"OpenAI API error: {e}")
        return "APIエラーが発生しました。しばらくして再実行してください。", False
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return "予期しないエラーが発生しました。しばらくして再実行してください。", False

def main():
    st.set_page_config(
        page_title="LLM Hello World",
        page_icon="🤖",
        layout="wide"
    )

    st.title("🤖 LLM Hello World")
    st.markdown("**Streamlit Community Cloud 上で動作する最小構成のLLMアプリです**")

    # OpenAIクライアントの初期化チェック
    client = initialize_openai_client()
    if not client:
        st.error("⚠️ 管理画面の *Secrets* に OPENAI_API_KEY を設定してください")
        st.stop()

    # サイドバー設定
    with st.sidebar:
        st.header("⚙️ 設定")
        model = st.selectbox(
            "モデル選択",
            ["gpt-4o-mini", "gpt-3.5-turbo", "gpt-4"],
            index=0,
            help="使用するOpenAIのモデルを選択してください"
        )
        temperature = st.slider(
            "Temperature",
            min_value=0.0,
            max_value=1.0,
            value=0.7,
            step=0.1,
            help="生成テキストのランダム性を調整します（0.0: 決定的, 1.0: 創造的）"
        )

        st.markdown("---")
        st.markdown("### 📊 現在の設定")
        st.write(f"**モデル**: {model}")
        st.write(f"**Temperature**: {temperature}")

    # メインエリア
    col1, col2 = st.columns([3, 1])

    with col1:
        user_input = st.text_area(
            "💬 質問を入力してください",
            height=120,
            max_chars=2000,
            placeholder="例: プログラミングについて教えてください",
            help="最大2000文字まで入力できます"
        )

    with col2:
        st.write("")  # 高さ調整のため
        st.write("")
        submit_button = st.button(
            "🚀 送信",
            type="primary",
            use_container_width=True
        )

    # 送信処理
    if submit_button:
        if not user_input.strip():
            st.warning("質問を入力してください。")
        else:
            with st.spinner("LLMが回答を生成中..."):
                response_text, success = call_openai_api(client, user_input.strip(), model, temperature)

            st.markdown("---")
            st.markdown("### 🤖 LLMの回答")

            if success:
                st.success("✅ 回答が生成されました")
                st.markdown(response_text)
            else:
                st.error("❌ エラーが発生しました")
                st.warning(response_text)

    # フッター
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666; padding: 20px;'>
            <p>🔗 <a href="https://github.com/anthropics/claude-code" target="_blank">GitHub Repository</a></p>
            <p><small>Powered by Streamlit Community Cloud & OpenAI API</small></p>
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()