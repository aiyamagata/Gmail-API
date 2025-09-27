"""
Gmail API クライアント
OAuth 2.0認証を使用してGmail APIでメール送信を行う
"""

import os
import base64
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# Gmail APIのスコープ
SCOPES = ['https://www.googleapis.com/auth/gmail.send']


class GmailClient:
    """Gmail APIを使用してメール送信を行うクライアントクラス"""
    
    def __init__(self, credentials_file='credentials.json', token_file='token.json'):
        """
        初期化
        
        Args:
            credentials_file (str): OAuth 2.0認証情報ファイルのパス
            token_file (str): トークンファイルのパス
        """
        self.credentials_file = credentials_file
        self.token_file = token_file
        self.service = None
        self._authenticate()
    
    def _authenticate(self):
        """OAuth 2.0認証を実行"""
        creds = None
        
        # 既存のトークンファイルがあるかチェック
        if os.path.exists(self.token_file):
            creds = Credentials.from_authorized_user_file(self.token_file, SCOPES)
        
        # 有効な認証情報がない場合は新しい認証フローを実行
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                if not os.path.exists(self.credentials_file):
                    raise FileNotFoundError(
                        f"認証情報ファイル '{self.credentials_file}' が見つかりません。"
                        "Google Cloud ConsoleでOAuth 2.0認証情報を作成してください。"
                    )
                
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_file, SCOPES)
                creds = flow.run_local_server(port=0)
            
            # トークンをファイルに保存
            with open(self.token_file, 'w') as token:
                token.write(creds.to_json())
        
        # Gmail APIサービスを構築
        self.service = build('gmail', 'v1', credentials=creds)
    
    def create_message(self, to, subject, body, is_html=False, attachments=None):
        """
        メールメッセージを作成
        
        Args:
            to (str): 宛先メールアドレス
            subject (str): 件名
            body (str): 本文
            is_html (bool): HTMLメールかどうか
            attachments (list): 添付ファイルのパスリスト
            
        Returns:
            dict: Gmail API用のメッセージオブジェクト
        """
        if attachments:
            message = MIMEMultipart()
        else:
            message = MIMEText(body, 'html' if is_html else 'plain', 'utf-8')
        
        message['to'] = to
        message['subject'] = subject
        
        if attachments:
            # 本文を追加
            message.attach(MIMEText(body, 'html' if is_html else 'plain', 'utf-8'))
            
            # 添付ファイルを追加
            for file_path in attachments:
                if os.path.exists(file_path):
                    with open(file_path, 'rb') as attachment:
                        part = MIMEBase('application', 'octet-stream')
                        part.set_payload(attachment.read())
                    
                    encoders.encode_base64(part)
                    part.add_header(
                        'Content-Disposition',
                        f'attachment; filename= {os.path.basename(file_path)}'
                    )
                    message.attach(part)
        
        # Base64エンコード
        raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')
        return {'raw': raw_message}
    
    def send_message(self, to, subject, body, is_html=False, attachments=None):
        """
        メールを送信
        
        Args:
            to (str): 宛先メールアドレス
            subject (str): 件名
            body (str): 本文
            is_html (bool): HTMLメールかどうか
            attachments (list): 添付ファイルのパスリスト
            
        Returns:
            dict: 送信結果
        """
        try:
            message = self.create_message(to, subject, body, is_html, attachments)
            sent_message = self.service.users().messages().send(
                userId='me', body=message).execute()
            
            return {
                'success': True,
                'message_id': sent_message['id'],
                'thread_id': sent_message['threadId']
            }
        except HttpError as error:
            return {
                'success': False,
                'error': str(error)
            }
    
    def send_simple_email(self, to, subject, body):
        """
        シンプルなテキストメールを送信
        
        Args:
            to (str): 宛先メールアドレス
            subject (str): 件名
            body (str): 本文
            
        Returns:
            dict: 送信結果
        """
        return self.send_message(to, subject, body, is_html=False)
    
    def send_html_email(self, to, subject, html_body):
        """
        HTMLメールを送信
        
        Args:
            to (str): 宛先メールアドレス
            subject (str): 件名
            html_body (str): HTML本文
            
        Returns:
            dict: 送信結果
        """
        return self.send_message(to, subject, html_body, is_html=True)
    
    def send_email_with_attachments(self, to, subject, body, attachments):
        """
        添付ファイル付きメールを送信
        
        Args:
            to (str): 宛先メールアドレス
            subject (str): 件名
            body (str): 本文
            attachments (list): 添付ファイルのパスリスト
            
        Returns:
            dict: 送信結果
        """
        return self.send_message(to, subject, body, is_html=False, attachments=attachments)
