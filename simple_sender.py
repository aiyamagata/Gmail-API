"""
シンプルなGmail送信スクリプト
コマンドライン引数または対話形式でメール送信
"""

import sys
import argparse
from gmail_client import GmailClient


def send_email_interactive():
    """対話形式でメール送信"""
    print("=== Gmail API メール送信ツール ===")
    
    try:
        gmail = GmailClient()
        print("Gmail API認証が完了しました。")
    except Exception as e:
        print(f"認証エラー: {e}")
        return
    
    # ユーザー入力
    to_email = input("宛先メールアドレス: ").strip()
    subject = input("件名: ").strip()
    
    print("本文を入力してください（終了時は空行を2回入力）:")
    body_lines = []
    empty_lines = 0
    
    while True:
        line = input()
        if line == "":
            empty_lines += 1
            if empty_lines >= 2:
                break
        else:
            empty_lines = 0
        body_lines.append(line)
    
    body = "\n".join(body_lines)
    
    # HTMLメールかどうか
    is_html = input("HTMLメールとして送信しますか？ (y/N): ").strip().lower() == 'y'
    
    # メール送信
    print("\nメールを送信中...")
    
    if is_html:
        result = gmail.send_html_email(to_email, subject, body)
    else:
        result = gmail.send_simple_email(to_email, subject, body)
    
    if result['success']:
        print(f"✅ メール送信成功!")
        print(f"メッセージID: {result['message_id']}")
    else:
        print(f"❌ メール送信失敗: {result['error']}")


def send_email_from_args(to_email, subject, body, is_html=False):
    """コマンドライン引数からメール送信"""
    try:
        gmail = GmailClient()
        
        if is_html:
            result = gmail.send_html_email(to_email, subject, body)
        else:
            result = gmail.send_simple_email(to_email, subject, body)
        
        if result['success']:
            print(f"✅ メール送信成功!")
            print(f"メッセージID: {result['message_id']}")
            return True
        else:
            print(f"❌ メール送信失敗: {result['error']}")
            return False
            
    except Exception as e:
        print(f"❌ エラーが発生しました: {e}")
        return False


def main():
    """メイン関数"""
    parser = argparse.ArgumentParser(description='Gmail API メール送信ツール')
    parser.add_argument('--to', help='宛先メールアドレス')
    parser.add_argument('--subject', help='件名')
    parser.add_argument('--body', help='本文')
    parser.add_argument('--html', action='store_true', help='HTMLメールとして送信')
    
    args = parser.parse_args()
    
    # コマンドライン引数がすべて指定されている場合は直接送信
    if args.to and args.subject and args.body:
        send_email_from_args(args.to, args.subject, args.body, args.html)
    else:
        # 対話形式で送信
        send_email_interactive()


if __name__ == "__main__":
    main()
