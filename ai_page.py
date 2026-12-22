import inspect
import random
import time
from datetime import datetime

import streamlit as st

from core.worldx_engine import WorldXEngine

try:
    from core.llm import VIETNAM_GEO_FACTS
except ImportError:
    VIETNAM_GEO_FACTS = ""

# ================= CẤU HÌNH TRANG (phải là lệnh st đầu tiên) =================
st.set_page_config(
    page_title="VietGeoAI Assistant",
    page_icon="🌏",
    layout="centered",
)

# ================= DỮ LIỆU CHÀO HỎI & GỢI Ý =================
GREETINGS = [
    "Xin chào! Mình là VietGeoAI. Bạn muốn khám phá điều gì về địa lý và văn hóa Việt Nam hôm nay?",
    "Chào bạn! Hôm nay chúng ta cùng tìm hiểu về lịch sử, di sản hay địa danh nào của Việt Nam nhé?",
    "Rất vui được gặp bạn! Hãy đặt bất kỳ câu hỏi nào về đất nước và con người Việt Nam.",
    "Chào mừng bạn đến với VietGeoAI! Bạn đang quan tâm tới vùng miền, danh thắng hay ẩm thực Việt Nam?",
    "Xin chào! Mình đã sẵn sàng đồng hành cùng bạn khám phá vẻ đẹp Việt Nam. Bạn muốn bắt đầu từ đâu?",
]

RESET_GREETINGS = [
    "Đã làm mới cuộc trò chuyện! Bạn muốn khám phá chủ đề nào tiếp theo?",
    "Trang giấy mới đã sẵn sàng. Hãy hỏi mình bất cứ điều gì về Việt Nam nhé!",
    "Cuộc trò chuyện đã được đặt lại. Hôm nay bạn muốn tìm hiểu về địa danh hay lịch sử nào?",
]

QUICK_PROMPTS = [
    "🍜 Đặc sản nổi bật của 3 miền Việt Nam",
    "🏯 Tóm tắt lịch sử Hoàng thành Thăng Long",
    "🏞️ Top 5 di sản UNESCO đẹp nhất Việt Nam",
    "🎭 Nguồn gốc nghệ thuật Nhã nhạc cung đình Huế",
]

# ================= CSS (XANH NƯỚC BIỂN ĐẬM + TRẮNG NỔI 3D) =================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap');

    @keyframes vgFadeUp {
        from { opacity: 0; transform: translateY(12px); }
        to   { opacity: 1; transform: translateY(0); }
    }
    @keyframes vgFloat {
        0%, 100% { transform: translateY(0px); }
        50%      { transform: translateY(-4px); }
    }
    @keyframes vgPulse {
        0%, 100% { transform: scale(1); opacity: 1; }
        50%      { transform: scale(1.3); opacity: 0.65; }
    }
    @keyframes vgShine {
        0%   { left: -130%; }
        55%  { left: 150%; }
        100% { left: 150%; }
    }

    /* Ẩn toàn bộ thanh & chữ mặc định của Streamlit */
    #MainMenu,
    footer,
    [data-testid="stToolbar"],
    [data-testid="stDecoration"],
    [data-testid="stStatusWidget"],
    [data-testid="InputInstructions"] {
        display: none !important;
        visibility: hidden !important;
    }
    header[data-testid="stHeader"] {
        background: transparent !important;
        height: 0px !important;
    }

    /* Nền xanh nước biển đậm có chiều sâu + lưới chấm sáng */
    .stApp {
        font-family: 'Be Vietnam Pro', 'Segoe UI', sans-serif !important;
        background-color: #0369A1 !important;
        background-image:
            radial-gradient(circle at 12% 10%, rgba(56, 189, 248, 0.55) 0%, transparent 42%),
            radial-gradient(circle at 88% 12%, rgba(37, 99, 235, 0.65) 0%, transparent 44%),
            radial-gradient(circle at 50% 95%, rgba(14, 165, 233, 0.48) 0%, transparent 48%),
            radial-gradient(rgba(255, 255, 255, 0.14) 1px, transparent 1px),
            linear-gradient(155deg, #0EA5E9 0%, #0369A1 46%, #1E3A8A 100%) !important;
        background-size: 100% 100%, 100% 100%, 100% 100%, 24px 24px, 100% 100% !important;
        background-attachment: fixed !important;
    }

    .block-container {
        max-width: 900px !important;
        padding-top: 1.5rem !important;
        padding-bottom: 1.5rem !important;
    }

    /* Khung trắng bóng nổi 3D */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: linear-gradient(180deg, #FFFFFF 0%, #F4FAFF 100%) !important;
        border: 1.5px solid rgba(255, 255, 255, 0.92) !important;
        border-radius: 26px !important;
        box-shadow:
            0 24px 54px -14px rgba(12, 74, 110, 0.55),
            0 8px 20px -6px rgba(15, 23, 42, 0.22),
            inset 0 1px 0 #FFFFFF !important;
    }

    /* Thanh cuộn tinh gọn */
    div[data-testid="stVerticalBlockBorderWrapper"] ::-webkit-scrollbar {
        width: 7px;
    }
    div[data-testid="stVerticalBlockBorderWrapper"] ::-webkit-scrollbar-track {
        background: #E0F2FE;
        border-radius: 99px;
    }
    div[data-testid="stVerticalBlockBorderWrapper"] ::-webkit-scrollbar-thumb {
        background: #38BDF8;
        border-radius: 99px;
    }
    div[data-testid="stVerticalBlockBorderWrapper"] ::-webkit-scrollbar-thumb:hover {
        background: #0284C7;
    }

    /* ================= HEADER ================= */
    .vg-header-wrap {
        display: flex;
        align-items: center;
        gap: 14px;
        background: #FFFFFF;
        padding: 12px 18px;
        border-radius: 18px;
        border: 1.5px solid #BAE6FD;
        box-shadow: 0 8px 20px -10px rgba(12, 74, 110, 0.28);
    }
    .vg-logo {
        position: relative;
        overflow: hidden;
        width: 52px;
        height: 52px;
        border-radius: 17px;
        background: linear-gradient(135deg, #38BDF8 0%, #0284C7 55%, #1D4ED8 100%);
        color: #FFFFFF !important;
        font-size: 26px;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
        border: 2px solid #FFFFFF;
        box-shadow:
            0 12px 24px -6px rgba(2, 132, 199, 0.55),
            inset 0 1px 0 rgba(255, 255, 255, 0.55);
        animation: vgFloat 3.6s ease-in-out infinite;
    }
    .vg-logo::after {
        content: "";
        position: absolute;
        top: 0;
        left: -130%;
        width: 55%;
        height: 100%;
        background: linear-gradient(105deg, transparent, rgba(255, 255, 255, 0.55), transparent);
        transform: skewX(-20deg);
        animation: vgShine 5s ease-in-out infinite;
    }
    .vg-title {
        font-family: 'Be Vietnam Pro', 'Segoe UI', sans-serif !important;
        color: #0F172A !important;
        -webkit-text-fill-color: #0F172A !important;
        font-size: 23px !important;
        font-weight: 800 !important;
        letter-spacing: -0.4px;
        line-height: 1.2;
        margin: 0 !important;
    }

    /* Đổi chữ GeoAI thành huy hiệu nổi bật: nền xanh đậm, chữ trắng */
    .vg-title span {
        display: inline-block;
        background: linear-gradient(135deg, #0284C7 0%, #1D4ED8 100%) !important;
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        padding: 1px 10px;
        margin: 0 2px;
        border-radius: 8px;
        box-shadow: 0 4px 10px -4px rgba(2, 132, 199, 0.55);
    }
    .vg-sub {
        font-family: 'Be Vietnam Pro', 'Segoe UI', sans-serif !important;
        color: #475569 !important;
        -webkit-text-fill-color: #475569 !important;
        font-size: 13px !important;
        font-weight: 600 !important;
        margin: 2px 0 0 0 !important;
    }

    /* ================= HUY HIỆU TRẠNG THÁI ================= */
    .vg-badge {
        display: inline-flex;
        align-items: center;
        gap: 7px;
        padding: 7px 14px;
        border-radius: 999px;
        font-family: 'Be Vietnam Pro', 'Segoe UI', sans-serif !important;
        font-size: 12.5px;
        font-weight: 700;
        border: 1.5px solid;
        white-space: nowrap;
        box-shadow: 0 4px 12px -4px rgba(2, 132, 199, 0.25);
    }
    .vg-badge-ready {
        background: #ECFDF5;
        color: #047857 !important;
        -webkit-text-fill-color: #047857 !important;
        border-color: #6EE7B7;
    }
    .vg-badge-busy {
        background: #FEF3C7;
        color: #B45309 !important;
        -webkit-text-fill-color: #B45309 !important;
        border-color: #FCD34D;
    }
    .vg-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #10B981;
        box-shadow: 0 0 8px rgba(16, 185, 129, 0.75);
        animation: vgPulse 1.8s ease-in-out infinite;
    }

    /* ================= BONG BÓNG CHAT AI ================= */
    [data-testid="stChatMessage"] {
        background: #F0F9FF !important;
        border: 1.5px solid #BAE6FD !important;
        border-left: 4px solid #0284C7 !important;
        border-radius: 18px !important;
        padding: 13px 17px !important;
        margin-right: 10% !important;
        margin-bottom: 12px !important;
        box-shadow: 0 10px 22px -12px rgba(2, 132, 199, 0.28) !important;
        animation: vgFadeUp 0.28s ease-out both;
    }
    [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
    [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p,
    [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] li,
    [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] strong {
        color: #0F172A !important;
        -webkit-text-fill-color: #0F172A !important;
        font-family: 'Be Vietnam Pro', 'Segoe UI', sans-serif !important;
        font-size: 15px;
        line-height: 1.62;
    }
    [data-testid="stChatMessage"] [data-testid="stCaptionContainer"] p {
        color: #0369A1 !important;
        -webkit-text-fill-color: #0369A1 !important;
        font-size: 12px !important;
        font-weight: 700 !important;
        margin-bottom: 4px !important;
    }

    /* ================= BONG BÓNG CHAT NGƯỜI DÙNG ================= */
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
        background: linear-gradient(135deg, #0284C7 0%, #1D4ED8 100%) !important;
        border: 1px solid rgba(255, 255, 255, 0.30) !important;
        border-left: none !important;
        border-bottom: 3.5px solid #1E3A8A !important;
        flex-direction: row-reverse !important;
        margin-right: 0 !important;
        margin-left: 14% !important;
        box-shadow: 0 14px 26px -10px rgba(2, 132, 199, 0.55) !important;
    }
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stMarkdownContainer"],
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stMarkdownContainer"] p,
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stMarkdownContainer"] strong,
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stCaptionContainer"] p {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
    }

    /* ================= NÚT GỢI Ý & LÀM MỚI (3D NỔI) ================= */
    .stButton > button {
        border-radius: 14px !important;
        font-family: 'Be Vietnam Pro', 'Segoe UI', sans-serif !important;
        min-height: 46px !important;
        background: linear-gradient(180deg, #FFFFFF 0%, #E0F2FE 100%) !important;
        border: 1.5px solid #7DD3FC !important;
        border-bottom: 3.5px solid #0284C7 !important;
        box-shadow: 0 8px 16px -8px rgba(2, 132, 199, 0.32) !important;
        transition: transform 0.16s ease, box-shadow 0.18s ease, background 0.18s ease !important;
    }
    .stButton > button p {
        color: #0C4A6E !important;
        -webkit-text-fill-color: #0C4A6E !important;
        font-size: 13.5px !important;
        font-weight: 700 !important;
    }
    .stButton > button:hover {
        background: linear-gradient(180deg, #E0F2FE 0%, #BAE6FD 100%) !important;
        border-color: #0284C7 !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 12px 22px -6px rgba(2, 132, 199, 0.42) !important;
    }
    .stButton > button:active {
        transform: translateY(1.5px) !important;
        border-bottom-width: 1.5px !important;
    }

    /* Nút Sao chép gọn sạch bên trong tin nhắn AI */
    [data-testid="stPopover"] > button {
        background: #FFFFFF !important;
        border: 1px solid #7DD3FC !important;
        border-radius: 10px !important;
        min-height: 30px !important;
        padding: 3px 12px !important;
        box-shadow: 0 2px 6px rgba(2, 132, 199, 0.12) !important;
    }
    [data-testid="stPopover"] > button p {
        color: #0369A1 !important;
        -webkit-text-fill-color: #0369A1 !important;
        font-size: 12px !important;
        font-weight: 700 !important;
    }
    [data-testid="stPopover"] > button:hover {
        background: #E0F2FE !important;
        border-color: #0284C7 !important;
    }

    /* ================= Ô NHẬP CHAT RÕ NÉT ================= */
    [data-testid="stChatInput"] {
        background: transparent !important;
        padding-top: 8px !important;
    }
    [data-testid="stChatInput"] > div {
        background: #FFFFFF !important;
        border: 2px solid #FFFFFF !important;
        border-radius: 18px !important;
        box-shadow: 0 14px 32px -10px rgba(12, 74, 110, 0.48) !important;
    }
    [data-testid="stChatInput"] > div:focus-within {
        border-color: #38BDF8 !important;
        box-shadow: 0 0 0 4px rgba(56, 189, 248, 0.38), 0 14px 34px -10px rgba(12, 74, 110, 0.52) !important;
    }
    [data-testid="stChatInput"] textarea {
        background: #FFFFFF !important;
        color: #0F172A !important;
        -webkit-text-fill-color: #0F172A !important;
        caret-color: #0284C7 !important;
        font-family: 'Be Vietnam Pro', 'Segoe UI', sans-serif !important;
        font-size: 15px !important;
        font-weight: 600 !important;
    }
    [data-testid="stChatInput"] textarea::placeholder {
        color: #64748B !important;
        -webkit-text-fill-color: #64748B !important;
        font-weight: 500 !important;
    }
    [data-testid="stChatInputSubmitButton"] {
        background: linear-gradient(135deg, #0EA5E9 0%, #1D4ED8 100%) !important;
        color: #FFFFFF !important;
        border-radius: 12px !important;
        box-shadow: 0 4px 12px rgba(2, 132, 199, 0.45) !important;
    }

    /* ================= TIÊU ĐỀ GỢI Ý & FOOTER ================= */
    .vg-suggest-title {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        color: #0C4A6E !important;
        -webkit-text-fill-color: #0C4A6E !important;
        font-family: 'Be Vietnam Pro', 'Segoe UI', sans-serif !important;
        font-weight: 800;
        font-size: 12px;
        letter-spacing: 0.6px;
        text-transform: uppercase;
        background: #E0F2FE;
        border: 1px solid #7DD3FC;
        padding: 5px 13px;
        border-radius: 999px;
        margin: 10px 0 8px 0;
    }
    .vg-footer {
        text-align: center;
        color: rgba(255, 255, 255, 0.90) !important;
        -webkit-text-fill-color: rgba(255, 255, 255, 0.90) !important;
        font-family: 'Be Vietnam Pro', 'Segoe UI', sans-serif !important;
        font-size: 13px;
        font-weight: 600;
        margin-top: 10px;
        text-shadow: 0 2px 6px rgba(12, 74, 110, 0.45);
    }
    .vg-footer strong {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ================= STATE =================
def init_state():
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": random.choice(GREETINGS),
                "time": datetime.now().strftime("%H:%M"),
            }
        ]


def get_engine():
    """Khởi tạo engine lần đầu khi cần (giao diện đã hiện trước), mỗi phiên một engine."""
    if "engine" not in st.session_state:
        with st.spinner("Đang khởi động VietGeoAI..."):
            st.session_state.engine = WorldXEngine()
    return st.session_state.engine


def clear_chat():
    st.session_state.pop("engine", None)
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": random.choice(RESET_GREETINGS),
            "time": datetime.now().strftime("%H:%M"),
        }
    ]


def send_quick_prompt(text: str):
    st.session_state.pending_prompt = text


init_state()


# ================= HUY HIỆU TRẠNG THÁI =================
def status_html(busy: bool) -> str:
    if busy:
        return (
            '<div style="display:flex;justify-content:flex-end;">'
            '<span class="vg-badge vg-badge-busy">⏳ Đang phản hồi...</span></div>'
        )
    return (
        '<div style="display:flex;justify-content:flex-end;">'
        '<span class="vg-badge vg-badge-ready"><span class="vg-dot"></span> Sẵn sàng</span></div>'
    )


# ================= GẮN DỮ KIỆN CHÍNH THỨC (VIETNAM_GEO_FACTS) =================
def build_grounded_prompt(user_question: str) -> str:
    if not VIETNAM_GEO_FACTS:
        return user_question
    return (
        "Dựa ưu tiên tuyệt đối vào nguồn dữ kiện chính thức sau để trả lời "
        "(không tự ý đổi số liệu, địa danh hay phủ định dữ kiện; vai trò của bạn "
        "chỉ là diễn đạt lại bằng văn phong tự nhiên, mạch lạc, dễ hiểu bằng tiếng Việt; "
        "không nhắc đến việc đọc từ dữ liệu được cung cấp):\n"
        f"{VIETNAM_GEO_FACTS}\n\n"
        f"Câu hỏi của người dùng: {user_question}"
    )


# ================= GỌI ENGINE (STREAMING) =================
def stream_answer(engine, text: str):
    """Generator trả về từng đoạn văn bản, tương thích các kiểu engine như bản gốc."""
    if hasattr(engine, "ask_stream"):
        for chunk in engine.ask_stream(text):
            if chunk:
                yield str(chunk)
        return

    sig = inspect.signature(engine.ask)
    if "stream" in sig.parameters:
        result = engine.ask(text, stream=True)
        if not isinstance(result, str) and hasattr(result, "__iter__"):
            for chunk in result:
                if chunk:
                    yield str(chunk)
            return
    else:
        result = engine.ask(text)
        if inspect.isgenerator(result):
            for chunk in result:
                if chunk:
                    yield str(chunk)
            return

    full = str(result)
    for i in range(0, len(full), 2):
        yield full[i : i + 2]
        time.sleep(0.012)


# ================= HIỂN THỊ 1 TIN NHẮN =================
def render_message(msg: dict):
    is_user = msg["role"] == "user"
    avatar = "🧑" if is_user else "🌏"
    name = "Bạn" if is_user else "VietGeoAI"

    with st.chat_message(msg["role"], avatar=avatar):
        st.caption(f"**{name}  •  {msg['time']}**")
        st.markdown(msg["content"])
        if not is_user:
            with st.popover("📋 Sao chép"):
                st.code(msg["content"], language=None)


# ================= HEADER =================
with st.container(border=True):
    c1, c2, c3 = st.columns([5.8, 2.4, 1.9], vertical_alignment="center")
    with c1:
        st.markdown(
            """
            <div class="vg-header-wrap notranslate" translate="no">
                <div class="vg-logo">🌏</div>
                <div>
                    <p class="vg-title">Viet<span>GeoAI</span> Assistant</p>
                    <p class="vg-sub">Khám phá địa lý, lịch sử &amp; văn hóa Việt Nam</p>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        status_slot = st.empty()
        status_slot.markdown(status_html(False), unsafe_allow_html=True)
    with c3:
        st.button("↺ Làm mới", key="vg_btn_reset", on_click=clear_chat, use_container_width=True)

# ================= NHẬN INPUT =================
typed = st.chat_input("Nhập câu hỏi khám phá Việt Nam tại đây...")
prompt = typed or st.session_state.pop("pending_prompt", None)

# ================= KHUNG CHAT =================
chat_area = st.container(height=530, border=True)

with chat_area:
    for m in st.session_state.messages:
        render_message(m)

    # Gợi ý chủ đề: chỉ hiện khi chưa có tin nhắn nào của người dùng
    has_user_msg = any(m["role"] == "user" for m in st.session_state.messages)
    if not has_user_msg and prompt is None:
        st.markdown(
            '<div class="vg-suggest-title">✨ Chủ đề gợi ý nổi bật</div>',
            unsafe_allow_html=True,
        )
        cols = st.columns(2, gap="small")
        for idx, text in enumerate(QUICK_PROMPTS):
            with cols[idx % 2]:
                st.button(
                    text,
                    key=f"quick_{idx}",
                    on_click=send_quick_prompt,
                    args=(text,),
                    use_container_width=True,
                )

    # ================= XỬ LÝ CÂU HỎI MỚI =================
    if prompt:
        user_msg = {
            "role": "user",
            "content": prompt.strip(),
            "time": datetime.now().strftime("%H:%M"),
        }
        st.session_state.messages.append(user_msg)
        render_message(user_msg)

        status_slot.markdown(status_html(True), unsafe_allow_html=True)

        with st.chat_message("assistant", avatar="🌏"):
            st.caption(f"**VietGeoAI  •  {datetime.now().strftime('%H:%M')}**")
            try:
                engine = get_engine()
                with st.spinner("Đang tìm hiểu câu trả lời..."):
                    grounded_prompt = build_grounded_prompt(user_msg["content"])
                    gen = stream_answer(engine, grounded_prompt)
                    first = next(gen, "")

                def full_stream():
                    if first:
                        yield first
                    yield from gen

                answer = st.write_stream(full_stream())
            except Exception as e:
                answer = f"Xin lỗi, đã có lỗi xảy ra: {e}"
                st.markdown(answer)

        if not isinstance(answer, str):
            answer = "".join(map(str, answer))

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer,
                "time": datetime.now().strftime("%H:%M"),
            }
        )
        status_slot.markdown(status_html(False), unsafe_allow_html=True)
        st.rerun()

st.markdown(
    '<div class="vg-footer"><strong>VietGeoAI © 2026</strong> • Nhấn Enter để gửi câu hỏi</div>',
    unsafe_allow_html=True,
)