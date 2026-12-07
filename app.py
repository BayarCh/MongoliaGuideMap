import json
import os
import urllib.request
from flask import Flask, jsonify, request
from flask_cors import CORS
import pandas as pd

# ===== CSV ДАТА УНШИХ =====
try:
    nature_df = pd.read_csv("Nature_His_multi_translated.csv", encoding="utf-8")
    camp_df = pd.read_csv("Tourist_camps_multi.csv", encoding="utf-8")
    print(
        f"Дата ачааллаа: Байгаль={len(nature_df)} бичлэг, Бааз={len(camp_df)} бичлэг"
    )
except Exception as e:
    print(f"Дата файл уншихад алдаа гарлаа: {e}")
    nature_df = pd.DataFrame()
    camp_df = pd.DataFrame()

AIMAG_INFO = {
    "Архангай": {
        "mn": "Архангай",
        "en": "Arkhangai",
        "kr": "아르항가이",
        "jp": "アルハンガイ",
        "cn": "前杭爱省",
        "ru": "Архангай",
        "aliases": ["архангай", "arkhangai"],
    },
    "Баян-Өлгий": {
        "mn": "Баян-Өлгий",
        "en": "Bayan-Ulgii",
        "kr": "바얀울기",
        "jp": "バヤンウルギー",
        "cn": "巴彦乌列盖省",
        "ru": "Баян-Улгий",
        "aliases": ["баян-өлгий", "баян улгий", "bayan-ulgii", "bayan olgii"],
    },
    "Баянхонгор": {
        "mn": "Баянхонгор",
        "en": "Bayankhongor",
        "kr": "바얀홍고르",
        "jp": "バヤンホンゴル",
        "cn": "巴彦洪戈尔省",
        "ru": "Баянхонгор",
        "aliases": ["баянхонгор", "bayankhongor"],
    },
    "Булган": {
        "mn": "Булган",
        "en": "Bulgan",
        "kr": "볼강",
        "jp": "ボルガン",
        "cn": "布尔干省",
        "ru": "Булган",
        "aliases": ["булган", "bulgan"],
    },
    "Говь-Алтай": {
        "mn": "Говь-Алтай",
        "en": "Govi-Altai",
        "kr": "고비알타이",
        "jp": "ゴビアルタイ",
        "cn": "戈壁阿尔泰省",
        "ru": "Говь-Алтай",
        "aliases": ["говь-алтай", "говь алтай", "govi-altai", "gobi-altai"],
    },
    "Говьсүмбэр": {
        "mn": "Говьсүмбэр",
        "en": "Govisumber",
        "kr": "고비숨베르",
        "jp": "ゴビスンベル",
        "cn": "戈壁苏木贝尔省",
        "ru": "Говьсумбэр",
        "aliases": ["говьсүмбэр", "govisumber"],
    },
    "Дархан-Уул": {
        "mn": "Дархан-Уул",
        "en": "Darkhan-Uul",
        "kr": "다르항올",
        "jp": "ダルハンオール",
        "cn": "达尔罕乌拉省",
        "ru": "Дархан-Уул",
        "aliases": ["дархан-уул", "дархан", "darkhan-uul", "darkhan"],
    },
    "Дорноговь": {
        "mn": "Дорноговь",
        "en": "Dornogovi",
        "kr": "도르노고비",
        "jp": "ドルノゴビ",
        "cn": "东戈壁省",
        "ru": "Дорноговь",
        "aliases": ["дорноговь", "dornogovi"],
    },
    "Дорнод": {
        "mn": "Дорнод",
        "en": "Dornod",
        "kr": "도르노드",
        "jp": "ドルノド",
        "cn": "东方省",
        "ru": "Дорнод",
        "aliases": ["дорнод", "dornod"],
    },
    "Дундговь": {
        "mn": "Дундговь",
        "en": "Dundgovi",
        "kr": "둔드고비",
        "jp": "ドンドゴビ",
        "cn": "中戈壁省",
        "ru": "Дундговь",
        "aliases": ["дундговь", "dundgovi"],
    },
    "Завхан": {
        "mn": "Завхан",
        "en": "Zavkhan",
        "kr": "자브항",
        "jp": "ザブハン",
        "cn": "扎布汗省",
        "ru": "Завхан",
        "aliases": ["завхан", "zavkhan"],
    },
    "Орхон": {
        "mn": "Орхон",
        "en": "Orkhon",
        "kr": "오르혼",
        "jp": "オルホン",
        "cn": "鄂尔浑省",
        "ru": "Орхон",
        "aliases": ["орхон", "orkhon"],
    },
    "Сэлэнгэ": {
        "mn": "Сэлэнгэ",
        "en": "Selenge",
        "kr": "셀렝게",
        "jp": "セレンゲ",
        "cn": "色楞格省",
        "ru": "Сэлэнгэ",
        "aliases": ["сэлэнгэ", "selenge"],
    },
    "Сүхбаатар": {
        "mn": "Сүхбаатар",
        "en": "Sukhbaatar",
        "kr": "수흐바타르",
        "jp": "スフバートル",
        "cn": "苏赫巴托尔省",
        "ru": "Сухэ-Батор",
        "aliases": ["сүхбаатар", "sukhbaatar"],
    },
    "Төв": {
        "mn": "Төв",
        "en": "Tuv",
        "kr": "토브",
        "jp": "トゥブ",
        "cn": "中央省",
        "ru": "Тув",
        "aliases": ["төв", "tuv", "tov", "töv"],
    },
    "Увс": {
        "mn": "Увс",
        "en": "Uvs",
        "kr": "옵스",
        "jp": "オブス",
        "cn": "乌布苏省",
        "ru": "Увс",
        "aliases": ["увс", "uvs", "ubs"],
    },
    "Улаанбаатар": {
        "mn": "Улаанбаатар",
        "en": "Ulaanbaatar",
        "kr": "울란바토르",
        "jp": "ウランバートル",
        "cn": "乌兰巴托",
        "ru": "Улан-Батор",
        "aliases": ["улаанбаатар", "уб", "ulaanbaatar", "ub"],
    },
    "Ховд": {
        "mn": "Ховд",
        "en": "Khovd",
        "kr": "호브드",
        "jp": "ホブド",
        "cn": "科布多省",
        "ru": "Ховд",
        "aliases": ["ховд", "khovd", "hovd"],
    },
    "Хэнтий": {
        "mn": "Хэнтий",
        "en": "Khentii",
        "kr": "헹티",
        "jp": "ヘンティー",
        "cn": "肯特省",
        "ru": "Хэнтий",
        "aliases": ["хэнтий", "khentii", "khentiy"],
    },
    "Хөвсгөл": {
        "mn": "Хөвсгөл",
        "en": "Khuvsgol",
        "kr": "홉스골",
        "jp": "フブスグル",
        "cn": "库苏古尔省",
        "ru": "Хувсгел",
        "aliases": ["хөвсгөл", "khuvsgol", "khovsgol", "khuvsgul", "hubsugul"],
    },
    "Өвөрхангай": {
        "mn": "Өвөрхангай",
        "en": "Uvurkhangai",
        "kr": "외부르항가이",
        "jp": "オブルハンガイ",
        "cn": "后杭爱省",
        "ru": "Уверхангай",
        "aliases": ["өвөрхангай", "uvurkhangai", "ovorkhangai"],
    },
    "Өмнөговь": {
        "mn": "Өмнөговь",
        "en": "Umnugovi",
        "kr": "옴노고비",
        "jp": "ウムヌゴビ",
        "cn": "南戈壁省",
        "ru": "Умнеговь",
        "aliases": ["өмнөговь", "umnugovi", "omnogovi", "south gobi"],
    },
}

CATEGORY_TRANSLATIONS = {
    "kr": {
        "Historical Sites": "역사 유적지",
        "Natural Wonders": "자연 경관",
        "Religious Sites": "종교 사원",
        "Resort": "리조트",
        "Spa_Resort": "스파 리조트",
        "Tourist_Camp": "여행자 캠프",
        "Tourist Camp": "여행자 캠프",
        "Gas_Station": "주유소",
        "Roadside_Diner": "도로변 식당",
        "Roadside Diner": "도로변 식당",
        "Airport": "공항",
        "Border_Crossing": "국경 검문소",
        "Border Crossing": "국경 검문소",
        "Health Spa": "헬스 스파",
        "Mare_Milk_Wellness": "마유 웰니스",
        "Children_Summer_Camp": "어린이 캠프",
        "Railway_Station": "기차역",
    },
    "jp": {
        "Historical Sites": "歴史遺跡",
        "Natural Wonders": "自然の景観",
        "Religious Sites": "宗教施設",
        "Resort": "リゾート",
        "Spa_Resort": "スパリゾート",
        "Tourist_Camp": "ツーリストキャンプ",
        "Tourist Camp": "ツーリストキャンプ",
        "Gas_Station": "ガソリンスタンド",
        "Roadside_Diner": "ロードサイド食堂",
        "Roadside Diner": "ロードサイド食堂",
        "Airport": "空港",
        "Border_Crossing": "国境検問所",
        "Border Crossing": "国境検問所",
        "Health Spa": "ヘルススパ",
        "Mare_Milk_Wellness": "馬乳ウェルネス",
        "Children_Summer_Camp": "サマーキャンプ",
        "Railway_Station": "鉄道駅",
    },
    "cn": {
        "Historical Sites": "历史古迹",
        "Natural Wonders": "自然奇观",
        "Religious Sites": "宗教场所",
        "Resort": "度假村",
        "Spa_Resort": "温泉度假村",
        "Tourist_Camp": "旅游营地",
        "Tourist Camp": "旅游营地",
        "Gas_Station": "加油站",
        "Roadside_Diner": "路边餐馆",
        "Roadside Diner": "路边餐馆",
        "Airport": "机场",
        "Border_Crossing": "边境口岸",
        "Border Crossing": "边境口岸",
        "Health Spa": "康养水疗",
        "Mare_Milk_Wellness": "马奶康养",
        "Children_Summer_Camp": "儿童夏令营",
        "Railway_Station": "火车站",
    },
    "ru": {
        "Historical Sites": "Исторические места",
        "Natural Wonders": "Природные чудеса",
        "Religious Sites": "Религиозные места",
        "Resort": "Курорты",
        "Spa_Resort": "Спа-курорты",
        "Tourist_Camp": "Турбазы",
        "Tourist Camp": "Турбазы",
        "Gas_Station": "АЗС",
        "Roadside_Diner": "Придорожные кафе",
        "Roadside Diner": "Придорожные кафе",
        "Airport": "Аэропорты",
        "Border_Crossing": "Пограничные пункты",
        "Border Crossing": "Пограничные пункты",
        "Health Spa": "Оздоровительные спа",
        "Mare_Milk_Wellness": "Кумысолечение и велнес",
        "Children_Summer_Camp": "Детские лагеря",
        "Railway_Station": "Железнодорожные станции",
    },
}

UI_LABELS = {
    "mn": {
        "nature_header": "=== 🏔️ {aimag} аймгийн Байгаль, түүхийн дурсгалт газрууд (Нийт {count}) ===",
        "camp_header": "=== 🏕️ {aimag} аймгийн Жуулчны бааз, үйлчилгээний газрууд (Нийт {count}) ===",
        "unnamed": "Нэргүй",
        "sum_suffix": " сум",
        "no_data": "{aimag} аймаг дээр одоогоор мэдээлэл олдсонгүй.",
    },
    "en": {
        "nature_header": "=== 🏔️ {aimag} — Nature & Historical Sites (Total {count}) ===",
        "camp_header": "=== 🏕️ {aimag} — Tourist Camps & Services (Total {count}) ===",
        "unnamed": "Unnamed",
        "sum_suffix": " soum",
        "no_data": "No places found for {aimag} at the moment.",
    },
    "kr": {
        "nature_header": "=== 🏔️ {aimag} 자연 및 역사 유적지 (총 {count}곳) ===",
        "camp_header": "=== 🏕️ {aimag} 여행자 캠프 및 편의시설 (총 {count}곳) ===",
        "unnamed": "이름 없음",
        "sum_suffix": " 솜",
        "no_data": "현재 {aimag} 지역에 등록된 정보가 없습니다.",
    },
    "jp": {
        "nature_header": "=== 🏔️ {aimag}の自然・歴史スポット（合計 {count}件） ===",
        "camp_header": "=== 🏕️ {aimag}のツーリストキャンプ・サービス施設（合計 {count}件） ===",
        "unnamed": "名称未設定",
        "sum_suffix": " ソム",
        "no_data": "現在、{aimag}の情報は見つかりませんでした。",
    },
    "cn": {
        "nature_header": "=== 🏔️ {aimag} 自然与历史古迹（共 {count} 处） ===",
        "camp_header": "=== 🏕️ {aimag} 旅游营地与服务设施（共 {count} 处） ===",
        "unnamed": "未命名",
        "sum_suffix": " 苏木",
        "no_data": "暂未找到 {aimag} 的相关信息。",
    },
    "ru": {
        "nature_header": "=== 🏔️ {aimag} — Природные и исторические места (Всего {count}) ===",
        "camp_header": "=== 🏕️ {aimag} — Турбазы и сервисы (Всего {count}) ===",
        "unnamed": "Без названия",
        "sum_suffix": " сомон",
        "no_data": "По региону {aimag} пока нет данных.",
    },
}

# CSV дээрх бодит төгсгөлүүдэд яг тааруулсан толь бичиг
NAME_SUFFIX_MAP = {
    "mn": ["mon"],
    "en": ["eng"],
    "kr": ["kr"],
    "jp": ["jp"],
    "cn": ["cn"],
    "ru": ["ru"],
}


def pick_name(row, df_columns, lang, default_label):
    """Name_* баганаас сонгосон хэлээр нэр авна; байхгүй/хоосон бол eng -> mon руу шилжинэ."""
    order = [lang]
    if lang != "en":
        order.append("en")
    if lang != "mn":
        order.append("mn")

    for l_code in order:
        for suf in NAME_SUFFIX_MAP.get(l_code, []):
            col = f"Name_{suf}"
            if col in df_columns:
                val = row.get(col)
                if pd.notna(val) and str(val).strip() != "":
                    return str(val).strip()
    return default_label


def pick_category(row, df_columns, lang):
    """Ангиллын нэрийг сонгосон хэлээр гаргана."""
    cat_mn = str(row.get("Category")).strip() if "Category" in df_columns and pd.notna(row.get("Category")) else ""
    cat_eng = str(row.get("Category_eng")).strip() if "Category_eng" in df_columns and pd.notna(row.get("Category_eng")) else ""

    if lang == "mn":
        return cat_mn or cat_eng or "Бусад"
    if lang == "en":
        return cat_eng or cat_mn or "Other"

    # kr, jp, cn, ru үед Category_eng түлхүүрээр толь бичгээс харна, олдохгүй бол Category_eng эсвэл Category
    mapped = CATEGORY_TRANSLATIONS.get(lang, {}).get(cat_eng)
    return mapped or cat_eng or cat_mn or "Other"


def pick_sum(row, df_columns, lang):
  """Сумын нэрийг хэлээр авна (mn, ru үед кирилл; бусад үед англи)."""
  if (
      lang in ["mn", "ru"]
      and "Sum_name_mon" in df_columns
      and pd.notna(row.get("Sum_name_mon"))
  ):
    val = str(row.get("Sum_name_mon")).strip()
    if val:
      return val
  if "Sum_name_eng" in df_columns and pd.notna(row.get("Sum_name_eng")):
    val = str(row.get("Sum_name_eng")).strip()
    if val:
      return val
  if "Sum_name_mon" in df_columns and pd.notna(row.get("Sum_name_mon")):
    return str(row.get("Sum_name_mon")).strip()
  return ""


def filter_by_aimag(df, aimag_key):
  """Aimag_name_mon эсвэл Aimag_name_eng баганаар яг таг тухайн аймгийг шүүнэ."""
  if df.empty:
    return df
  info = AIMAG_INFO.get(aimag_key, {})
  mon_target = info.get("mn", aimag_key).strip().lower()
  eng_target = info.get("en", "").strip().lower()

  mask = pd.Series(False, index=df.index)
  if "Aimag_name_mon" in df.columns:
    col_mon = df["Aimag_name_mon"].astype(str).str.strip().str.lower()
    mask = mask | (col_mon == mon_target) | (col_mon == f"{mon_target} аймаг")
  if "Aimag_name_eng" in df.columns and eng_target:
    col_eng = df["Aimag_name_eng"].astype(str).str.strip().str.lower()
    mask = mask | (col_eng == eng_target) | (col_eng == f"{eng_target} aimag")

  return df[mask]


def detect_aimag(user_message):
    msg_lower = user_message.lower().strip()
    for aimag_key, info in AIMAG_INFO.items():
        candidates = [
            aimag_key.lower(),
            info["mn"].lower(),
            info["en"].lower(),
            info["kr"].lower(),
            info["jp"].lower(),
            info["cn"].lower(),
            info["ru"].lower(),
        ] + [a.lower() for a in info.get("aliases", [])]

        for c in candidates:
            if c and c in msg_lower:
                return aimag_key
    return None


def get_places_by_aimag(aimag_key, lang="mn"):
    lang = lang if lang in UI_LABELS else "mn"
    labels = UI_LABELS[lang]
    aimag_info = AIMAG_INFO.get(aimag_key, {"mn": aimag_key, "en": aimag_key})
    display_aimag = aimag_info.get(lang) or aimag_info.get("en") or aimag_key

    output = []

    # 1. БАЙГАЛИЙН БОЛОН ТҮҮХЭН ДУРСГАЛТ ГАЗРУУД
    nature = filter_by_aimag(nature_df, aimag_key)
    if not nature.empty:
        output.append(
            labels["nature_header"].format(aimag=display_aimag, count=len(nature))
        )
        nature_copy = nature.copy()
        nature_copy["_cat_disp"] = nature_copy.apply(
            lambda r: pick_category(r, nature_copy.columns, lang), axis=1
        )
        for category, group in nature_copy.groupby("_cat_disp", sort=False):
            output.append(f"\n📍 **{category} ({len(group)}):**")
            for _, row in group.iterrows():
                name = pick_name(row, nature_copy.columns, lang, labels["unnamed"])
                sum_val = pick_sum(row, nature_copy.columns, lang)
                sum_name = f" - {sum_val}{labels['sum_suffix']}" if sum_val else ""
                output.append(f"  • {name}{sum_name}")

    # 2. ЖУУЛЧНЫ БААЗ, ҮЙЛЧИЛГЭЭНИЙ ГАЗРУУД
    camps = filter_by_aimag(camp_df, aimag_key)
    if not camps.empty:
        output.append(
            labels["camp_header"].format(aimag=display_aimag, count=len(camps))
        )
        camps_copy = camps.copy()
        camps_copy["_cat_disp"] = camps_copy.apply(
            lambda r: pick_category(r, camps_copy.columns, lang), axis=1
        )
        for category, group in camps_copy.groupby("_cat_disp", sort=False):
            output.append(f"\n🏢 **{category} ({len(group)}):**")
            for _, row in group.iterrows():
                name = pick_name(row, camps_copy.columns, lang, labels["unnamed"])
                sum_val = pick_sum(row, camps_copy.columns, lang)
                sum_name = f" - {sum_val}{labels['sum_suffix']}" if sum_val else ""
                output.append(f"  • {name}{sum_name}")

    if not output:
        return labels["no_data"].format(aimag=display_aimag)

    return "\n".join(output)


# ===== FLASK СЕРВЕР =====
app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")


def generate_ai_response(user_query, lang="mn", travelmap_data=""):
    if not GEMINI_API_KEY:
        return "API Key тохируулаагүй байна."

    system_prompt = (
        "Та бол зөвхөн Travelmap.mn платформын өгөгдөлд үндэслэн хариулдаг AI Аяллын Гид юм.\n"
        f"Хэрэглэгчийн сонгосон хэлний код: '{lang}'. Хариултаа '{lang}' хэлээр (mn=Монгол, en=Англи, kr=Солонгос, jp=Япон, cn=Хятад, ru=Орос) эелдэг, цэгцтэй бичнэ үү.\n\n"
    )

    if travelmap_data:
        full_prompt = (
            f"{system_prompt}TRAVELMAP.MN ДАТА САНГИЙН ЭХ СУРВАЛЖ:\n{travelmap_data}\n\n"
            f"ХЭРЭГЛЭГЧИЙН АСУУЛТ: {user_query}"
        )
    else:
        full_prompt = f"{system_prompt}ХЭРЭГЛЭГЧИЙН АСУУЛТ: {user_query}"

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"
    headers = {"Content-Type": "application/json"}
    payload = {"contents": [{"parts": [{"text": full_prompt}]}]}

    try:
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            url, data=data, headers=headers, method="POST"
        )
        with urllib.request.urlopen(req) as response:
            res = json.loads(response.read().decode("utf-8"))
            candidates = res.get("candidates", [])
            if candidates:
                parts = candidates[0].get("content", {}).get("parts", [])
                if parts:
                    return parts[0].get("text", "").strip()
    except Exception as e:
        return f"AI Холболтын алдаа: {e}"

    return "Хариу ирсэнгүй."


@app.route("/generate", methods=["POST", "OPTIONS"])
@app.route("/chat", methods=["POST", "OPTIONS"])
def generate():
    if request.method == "OPTIONS":
        return "", 200

    data = request.get_json() or {}
    user_message = (data.get("prompt") or data.get("message") or "").strip()
    lang = (data.get("lang") or "mn").lower().strip()

    print(f"\n[ИРСЭН АСУУЛТ]: {user_message} | [ХЭЛ]: {lang}")

    if not user_message:
        return jsonify({"error": "Асуулт хоосон байна"}), 400

    matched_aimag = detect_aimag(user_message)

    if matched_aimag:
        print(f"[ШҮҮСЭН АЙМАГ]: {matched_aimag}")
        db_places = get_places_by_aimag(matched_aimag, lang=lang)
        return jsonify({"response": db_places, "reply": db_places})

    ai_text = generate_ai_response(user_message, lang=lang)
    return jsonify({"response": ai_text, "reply": ai_text})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)