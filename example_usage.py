"""
Gmail API 使用例
GmailClientクラスを使用したメール送信のサンプルコード
"""

from gmail_client import GmailClient


def main():
    """メイン実行関数"""
    
    # Gmailクライアントを初期化
    try:
        gmail = GmailClient()
        print("Gmail API認証が完了しました。")
    except Exception as e:
        print(f"認証エラー: {e}")
        return
    
    # 送信先メールアドレス（実際の使用時は適切なアドレスに変更してください）
    to_email = "tgifai58@gmail.com"
    
    # 1. シンプルなテキストメールを送信
    print("\n=== シンプルなテキストメール送信 ===")
    result = gmail.send_simple_email(
        to=to_email,
        subject="テストメール - テキスト形式",
        body="これはGmail APIを使用したテストメールです。\n\n送信者: Python Gmail Client"
    )
    
    if result['success']:
        print(f"メール送信成功! メッセージID: {result['message_id']}")
    else:
        print(f"メール送信失敗: {result['error']}")
    
    # 2. HTMLメールを送信
    print("\n=== HTMLメール送信 ===")
    html_body = """
    <html>
        <body>
            <h2>HTMLメールテスト</h2>
            <p>これは<strong>HTML形式</strong>のメールです。</p>
            <ul>
                <li>項目1</li>
                <li>項目2</li>
                <li>項目3</li>
            </ul>
            <p style="color: blue;">色付きテキストのテスト</p>
        </body>
    </html>
    """
    
    result = gmail.send_html_email(
        to=to_email,
        subject="テストメール - HTML形式",
        html_body=html_body
    )
    
    if result['success']:
        print(f"HTMLメール送信成功! メッセージID: {result['message_id']}")
    else:
        print(f"HTMLメール送信失敗: {result['error']}")
    
    # 3. 添付ファイル付きメールを送信（添付ファイルがある場合）
    print("\n=== 添付ファイル付きメール送信 ===")
    # 実際のファイルパスに変更してください
    attachments = []  # 例: ["/path/to/file1.pdf", "/path/to/file2.txt"]
    
    if attachments:
        result = gmail.send_email_with_attachments(
            to=to_email,
            subject="テストメール - 添付ファイル付き",
            body="このメールには添付ファイルが含まれています。",
            attachments=attachments
        )
        
        if result['success']:
            print(f"添付ファイル付きメール送信成功! メッセージID: {result['message_id']}")
        else:
            print(f"添付ファイル付きメール送信失敗: {result['error']}")
    else:
        print("添付ファイルが指定されていないため、スキップします。")


def send_custom_email(to_email, subject, body, is_html=False):
    """
    カスタムメール送信関数
    
    Args:
        to_email (str): 宛先メールアドレス
        subject (str): 件名
        body (str): 本文
        is_html (bool): HTMLメールかどうか
    """
    try:
        gmail = GmailClient()
        
        if is_html:
            result = gmail.send_html_email(to_email, subject, body)
        else:
            result = gmail.send_simple_email(to_email, subject, body)
        
        if result['success']:
            print(f"メール送信成功! メッセージID: {result['message_id']}")
            return True
        else:
            print(f"メール送信失敗: {result['error']}")
            return False
            
    except Exception as e:
        print(f"エラーが発生しました: {e}")
        return False


if __name__ == "__main__":
    # メイン実行
    main()
    
    # カスタムメール送信の例
    print("\n=== カスタムメール送信例 ===")
    send_custom_email(
        to_email="tgifai58@gmail.com",
        subject="カスタムメールテスト",
        body="これはカスタム関数を使用したメール送信のテストです。",
        is_html=False
    )
