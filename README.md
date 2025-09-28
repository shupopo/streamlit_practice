# LLM Hello World - Streamlit App

Streamlit Community Cloud上で動作する最小構成のLLMアプリです。

## 機能

- テキスト入力による質問
- OpenAI APIを使用したLLM応答生成
- モデル選択（gpt-4o-mini, gpt-3.5-turbo, gpt-4）
- Temperature調整
- エラーハンドリング

## セットアップ

### ローカル実行

1. 依存関係のインストール:
```bash
pip install -r requirements.txt
```

2. 環境変数の設定:
`.env.example`をコピーして`.env`ファイルを作成し、OpenAI API Keyを設定:
```bash
cp .env.example .env
# .envファイルを編集してOPENAI_API_KEYを設定
```

3. アプリの起動:
```bash
streamlit run app.py
```

### Streamlit Community Cloudでのデプロイ

1. GitHubにリポジトリをプッシュ
2. Streamlit Community Cloudでアプリを作成
3. Secrets管理で`OPENAI_API_KEY`を設定
4. 自動デプロイが開始されます

## ファイル構成

```
.
├── app.py                 # メインアプリケーション
├── requirements.txt       # Python依存関係
├── .env.example          # 環境変数のテンプレート
├── .gitignore            # Git除外設定
├── .streamlit/
│   └── config.toml       # Streamlit設定
├── youkenteigi.md        # 要件定義書
└── README.md             # このファイル
```

## 要件

- Python 3.11+
- OpenAI API Key
- インターネット接続