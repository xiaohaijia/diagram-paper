"""通知渠道示例。调用方提供渠道，通知服务保存该引用。"""
from abc import ABC, abstractmethod


class Channel(ABC):
    @abstractmethod
    def send(self, text: str) -> str:
        pass


class Inbox(Channel):
    def send(self, text: str) -> str:
        return f"站内信 · {text}"


class Notifier:
    def __init__(self, channel: Channel):
        self.channel = channel

    def notify(self, text: str) -> str:
        return self.channel.send(text)
