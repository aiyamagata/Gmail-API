# Gmail API メール送信プログラム

Gmail APIを使用してOAuth 2.0認証でメールを送信するPythonプログラムです。

## 機能

- OAuth 2.0認証による安全なメール送信
- テキストメールとHTMLメールの送信
- 添付ファイル付きメールの送信
- シンプルなAPIで簡単に使用可能

## 必要なライブラリ

```bash
pip install -r requirements.txt
```

## セットアップ手順

### 1. Google Cloud Consoleでの設定

1. [Google Cloud Console](https://console.cloud.google.com/)にアクセス
2. 新しいプロジェクトを作成または既存のプロジェクトを選択
3. Gmail APIを有効化
   - 「APIとサービス」→「ライブラリ」→「Gmail API」を検索→「有効にする」
4. OAuth 2.0認証情報を作成
   - 「APIとサービス」→「認証情報」→「認証情報を作成」→「OAuth クライアント ID」
   - アプリケーションの種類：「デスクトップアプリケーション」
   - 名前を入力して作成
5. 認証情報をダウンロード
   - 作成したOAuth クライアント IDの「ダウンロード」ボタンをクリック
   - ダウンロードしたJSONファイルを`credentials.json`として保存

### 2. ファイル配置

```
Gmail API/
├── credentials.json    # Google Cloud Consoleからダウンロードした認証情報
├── requirements.txt    # 必要なライブラリ
├── gmail_client.py     # Gmail APIクライアントクラス
├── example_usage.py    # 使用例
├── simple_sender.py    # シンプルな送信スクリプト
└── README.md          # このファイル
```

## 使用方法

### 基本的な使用方法

```python
from gmail_client import GmailClient

# Gmailクライアントを初期化
gmail = GmailClient()

# シンプルなテキストメールを送信
result = gmail.send_simple_email(
    to="recipient@example.com",
    subject="テストメール",
    body="これはテストメールです。"
)

if result['success']:
    print(f"送信成功! メッセージID: {result['message_id']}")
else:
    print(f"送信失敗: {result['error']}")
```

### HTMLメールの送信

```python
html_body = """
<html>
    <body>
        <h2>HTMLメール</h2>
        <p>これは<strong>HTML形式</strong>のメールです。</p>
    </body>
</html>
"""

result = gmail.send_html_email(
    to="recipient@example.com",
    subject="HTMLメールテスト",
    html_body=html_body
)
```

### 添付ファイル付きメールの送信

```python
attachments = ["/path/to/file1.pdf", "/path/to/file2.txt"]

result = gmail.send_email_with_attachments(
    to="recipient@example.com",
    subject="添付ファイル付きメール",
    body="添付ファイルをご確認ください。",
    attachments=attachments
)
```

### コマンドラインからの使用

#### 対話形式

```bash
python simple_sender.py
```

#### コマンドライン引数

```bash
python simple_sender.py --to "recipient@example.com" --subject "テスト" --body "メール本文"
```

#### HTMLメール

```bash
python simple_sender.py --to "recipient@example.com" --subject "HTMLテスト" --body "<h1>HTMLメール</h1>" --html
```

## ファイル構成

### gmail_client.py
- `GmailClient`クラス: Gmail APIのメインクライアント
- OAuth 2.0認証の自動処理
- メール作成・送信機能

### example_usage.py
- 基本的な使用例
- テキストメール、HTMLメール、添付ファイル付きメールの例

### simple_sender.py
- コマンドライン用のシンプルな送信スクリプト
- 対話形式とコマンドライン引数対応

## 認証について

初回実行時、ブラウザが自動的に開き、Googleアカウントでの認証が求められます。認証後、`token.json`ファイルが作成され、以降は自動的に認証されます。

## エラーハンドリング

プログラムは以下のエラーを適切に処理します：

- 認証エラー
- ネットワークエラー
- Gmail APIエラー
- ファイル読み込みエラー

## 注意事項

1. `credentials.json`ファイルは機密情報を含むため、Gitにコミットしないでください
2. 送信先のメールアドレスは実際に存在するものを使用してください
3. Gmail APIには送信制限があります（1日あたりの送信数など）
4. 初回認証時はブラウザでの認証が必要です

## トラブルシューティング

### 認証エラー
- `credentials.json`ファイルが正しい場所にあるか確認
- Google Cloud ConsoleでGmail APIが有効化されているか確認
- OAuth 2.0認証情報が正しく設定されているか確認

### 送信エラー
- 宛先メールアドレスが正しいか確認
- インターネット接続を確認
- Gmail APIの送信制限に達していないか確認

## ライセンス

このプログラムはMITライセンスの下で提供されています。
