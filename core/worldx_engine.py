import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq, AuthenticationError, APIError

# Nạp biến từ file .env nếu chạy trên máy local
load_dotenv(override=True)

GROQ_FALLBACK_MODELS = [
    "qwen/qwen3.8-27b",
    "openai/gpt-oss-120b",
    "openai/gpt-oss-20b",
]


class WorldXEngine:
    def __init__(self):
        groq_key = ""

        # 1. Ưu tiên lấy từ Streamlit Secrets (khi chạy trên web)
        try:
            if "GROQ_API_KEY" in st.secrets:
                groq_key = st.secrets["GROQ_API_KEY"]
        except Exception:
            pass

        # 2. Nếu không có (đang chạy ở máy nhà), lấy từ file .env / biến môi trường
        if not groq_key:
            groq_key = os.getenv("GROQ_API_KEY") or os.getenv("API") or ""

        self.api_key = str(groq_key).strip().strip('"').strip("'")

        if not self.api_key:
            raise ValueError("❌ Không tìm thấy GROQ_API_KEY trong Streamlit Secrets hoặc file .env!")

        self.client = Groq(api_key=self.api_key)
        self.models = GROQ_FALLBACK_MODELS
        self.history = []

    def _clean_stream(self, raw_generator):
        in_think = False
        buffer = ""
        for chunk in raw_generator:
            text = chunk.choices[0].delta.content or ""
            if not text:
                continue
            buffer += text
            while True:
                if not in_think:
                    start_idx = buffer.find("<think>")
                    if start_idx != -1:
                        if start_idx > 0:
                            yield buffer[:start_idx]
                        buffer = buffer[start_idx + 7:]
                        in_think = True
                    else:
                        safe_len = max(0, len(buffer) - 7)
                        if safe_len > 0:
                            yield buffer[:safe_len]
                            buffer = buffer[safe_len:]
                        break
                else:
                    end_idx = buffer.find("</think>")
                    if end_idx != -1:
                        buffer = buffer[end_idx + 8:].lstrip("\n")
                        in_think = False
                    else:
                        if len(buffer) > 8:
                            buffer = buffer[-8:]
                        break
        if not in_think and buffer:
            yield buffer

    def _stream_with_fallback(self, question: str):
        messages = self.history + [{"role": "user", "content": question}]
        last_error = None

        for model_name in self.models:
            has_yielded = False
            full_reply = ""
            try:
                stream = self.client.chat.completions.create(
                    model=model_name,
                    messages=messages,
                    stream=True,
                )
                for clean_chunk in self._clean_stream(stream):
                    has_yielded = True
                    full_reply += clean_chunk
                    yield clean_chunk

                if has_yielded:
                    self.history.append({"role": "user", "content": question})
                    self.history.append({"role": "assistant", "content": full_reply})
                    return

            except AuthenticationError as e:
                # Hiển thị thêm đầu/cuối key để dễ kiểm tra nếu vẫn sai
                preview = f"{self.api_key[:7]}...{self.api_key[-4:]}" if len(self.api_key) > 10 else "trống"
                yield f"❌ Lỗi xác thực API Key Groq (401) [Key đang đọc: `{preview}`]: {e.message}"
                return
            except APIError as e:
                last_error = f"[{model_name}] HTTP {e.status_code}: {e.message}"
                if has_yielded:
                    yield f"\n\n⚠️ Mất kết nối giữa chừng trên {model_name}."
                    return
                print(f"[Fallback] {last_error} -> Đang chuyển model...")
                continue

        yield f"❌ Tất cả model đều thất bại. Chi tiết cuối: {last_error}"

    def ask(self, question: str) -> str:
        return "".join(self._stream_with_fallback(question))

    def ask_stream(self, question: str, callback=None):
        gen = self._stream_with_fallback(question)
        if callback is not None:
            buffer = ""
            for chunk in gen:
                buffer += chunk
                callback(buffer)
            return buffer
        return gen

    def reset(self):
        self.history.clear()
