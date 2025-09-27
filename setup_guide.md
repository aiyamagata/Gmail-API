# Gmail API セットアップガイド

このガイドでは、Gmail APIを使用してメール送信プログラムをセットアップする手順を詳しく説明します。

## 前提条件

- Python 3.7以上
- Googleアカウント
- インターネット接続

## ステップ1: Google Cloud Consoleでの設定

### 1.1 プロジェクトの作成

1. [Google Cloud Console](https://console.cloud.google.com/)にアクセス
2. 新しいプロジェクトを作成
   - 画面上部のプロジェクト選択ドロップダウンをクリック
   - 「新しいプロジェクト」を選択
   - プロジェクト名を入力（例：「Gmail API Test」）
   - 「作成」をクリック

### 1.2 Gmail APIの有効化

1. 左側のメニューから「APIとサービス」→「ライブラリ」を選択
2. 検索ボックスに「Gmail API」と入力
3. 「Gmail API」を選択
4. 「有効にする」ボタンをクリック

### 1.3 OAuth 2.0認証情報の作成

1. 左側のメニューから「APIとサービス」→「認証情報」を選択
2. 「認証情報を作成」→「OAuth クライアント ID」を選択
3. 初回の場合は「OAuth同意画面」の設定が必要
   - 「OAuth同意画面」タブを選択
   - 「外部」を選択（個人使用の場合は「内部」も可）
   - 「作成」をクリック
   - アプリケーション名を入力（例：「Gmail API Client」）
   - ユーザーサポートメールを選択
   - 開発者連絡先情報を入力
   - 「保存して次へ」をクリック
   - スコープはデフォルトのまま「保存して次へ」
   - テストユーザーを追加（自分のメールアドレス）
   - 「保存して次へ」→「ダッシュボードに戻る」

4. 「認証情報」タブに戻り、「認証情報を作成」→「OAuth クライアント ID」を選択
5. アプリケーションの種類：「デスクトップアプリケーション」を選択
6. 名前を入力（例：「Gmail API Desktop Client」）
7. 「作成」をクリック

### 1.4 認証情報のダウンロード

1. 作成したOAuth クライアント IDの右側にある「ダウンロード」ボタンをクリック
2. ダウンロードしたJSONファイルを`credentials.json`として保存
3. このファイルをGmail APIディレクトリに配置

## ステップ2: Python環境のセットアップ

### 2.1 仮想環境の作成（推奨）

```bash
# 仮想環境を作成
python -m venv gmail_api_env

# 仮想環境をアクティベート
# Windows
gmail_api_env\Scripts\activate
# macOS/Linux
source gmail_api_env/bin/activate
```

### 2.2 必要なライブラリのインストール

```bash
pip install -r requirements.txt
```

## ステップ3: 初回認証の実行

### 3.1 認証の実行

```bash
python example_usage.py
```

初回実行時：
1. ブラウザが自動的に開きます
2. Googleアカウントでログイン
3. アプリケーションの権限を確認
4. 「許可」をクリック
5. 認証が完了すると`token.json`ファイルが作成されます

### 3.2 認証の確認

認証が成功すると、以下のメッセージが表示されます：
```
Gmail API認証が完了しました。
```

## ステップ4: メール送信のテスト

### 4.1 基本的なテスト

```python
from gmail_client import GmailClient

gmail = GmailClient()
result = gmail.send_simple_email(
    to="your-email@example.com",  # 実際のメールアドレスに変更
    subject="テストメール",
    body="Gmail APIのテストです。"
)

if result['success']:
    print("送信成功!")
else:
    print(f"送信失敗: {result['error']}")
```

### 4.2 コマンドラインからのテスト

```bash
python simple_sender.py --to "your-email@example.com" --subject "テスト" --body "コマンドラインからのテストメール"
```

## トラブルシューティング

### 認証エラー

**エラー**: `FileNotFoundError: 認証情報ファイル 'credentials.json' が見つかりません`

**解決方法**:
1. `credentials.json`ファイルが正しい場所にあるか確認
2. ファイル名が正確か確認（拡張子を含む）
3. Google Cloud Consoleから正しくダウンロードしたか確認

**エラー**: `Access blocked: This app's request is invalid`

**解決方法**:
1. OAuth同意画面でテストユーザーに自分のメールアドレスを追加
2. アプリケーションが「テスト中」の状態であることを確認
3. 必要に応じてアプリケーションを「公開」に変更

### 送信エラー

**エラー**: `The email address that you're trying to send to does not exist`

**解決方法**:
1. 宛先メールアドレスが正しいか確認
2. メールアドレスの形式が正しいか確認

**エラー**: `Daily Limit Exceeded`

**解決方法**:
1. Gmail APIの送信制限に達している
2. 24時間後に再試行
3. Google Cloud Consoleでクォータを確認

### ネットワークエラー

**エラー**: `Connection timeout`

**解決方法**:
1. インターネット接続を確認
2. ファイアウォール設定を確認
3. プロキシ設定がある場合は適切に設定

## セキュリティのベストプラクティス

1. **認証情報の保護**
   - `credentials.json`と`token.json`をGitにコミットしない
   - `.gitignore`に追加する
   - 適切なファイル権限を設定する

2. **環境変数の使用**
   ```python
   import os
   
   # 環境変数から認証情報を読み込み
   credentials_file = os.getenv('GMAIL_CREDENTIALS_FILE', 'credentials.json')
   ```

3. **スコープの最小化**
   - 必要最小限のスコープのみを要求
   - 現在のスコープ: `https://www.googleapis.com/auth/gmail.send`

## 次のステップ

1. **バッチ送信機能の追加**
2. **テンプレート機能の実装**
3. **エラーログの実装**
4. **設定ファイルの外部化**
5. **Webインターフェースの作成**

## 参考資料

- [Gmail API ドキュメント](https://developers.google.com/gmail/api)
- [Google Auth ライブラリ](https://google-auth.readthedocs.io/)
- [OAuth 2.0 認証フロー](https://developers.google.com/identity/protocols/oauth2)
