"""Build downloadable static ZIP archives for curated sticker packs.

从 media/ 原图直接打包（不改格式、不压缩画质），压缩包内使用易读的中文文件名，
方便在手机或电脑解压后直接导入微信 / QQ / Telegram。
"""

from __future__ import annotations

import os
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MEDIA_DIR = ROOT / "media"
PACKS_DIR = ROOT / "packs"
FIXED_ZIP_TIME = (2026, 12, 2, 0, 0, 0)

GEMINI_MAOER_FILES: list[tuple[str, str]] = [
    ("gemini-maoer-01-hai.png", "01-嗨.png"),
    ("gemini-maoer-02-daku.png", "02-大哭.png"),
    ("gemini-maoer-03-qigugu.png", "03-气鼓鼓.png"),
    ("gemini-maoer-04-dianzan.png", "04-点赞.png"),
    ("gemini-maoer-05-geini-xiaoxinxin.png", "05-给你小心心.png"),
    ("gemini-maoer-06-shuila.png", "06-睡啦.png"),
    ("gemini-maoer-07-shoudao.png", "07-收到.png"),
    ("gemini-maoer-08-toutou-kan.png", "08-偷偷看.png"),
    ("gemini-maoer-09-naodai-maoyan.png", "09-脑袋冒烟.png"),
    ("gemini-maoer-10-haolihai.png", "10-好厉害.png"),
    ("gemini-maoer-11-haixiu.png", "11-害羞.png"),
    ("gemini-maoer-12-miaomiaomiao.png", "12-喵喵喵.png"),
    ("gemini-maoer-13-qianpai-chigua.png", "13-前排吃瓜.png"),
    ("gemini-maoer-14-kafei-xuming.png", "14-咖啡续命.png"),
    ("gemini-maoer-15-zhenjing.png", "15-震惊.png"),
    ("gemini-maoer-16-dasheng-han.png", "16-大声喊.png"),
    ("gemini-maoer-17-kaifan-la.png", "17-开饭啦.png"),
    ("gemini-maoer-18-dingzhu-hudie.png", "18-盯住蝴蝶.png"),
    ("gemini-maoer-19-jiangzhi.png", "19-降智.png"),
    ("gemini-maoer-20-guozai.png", "20-过载.png"),
    ("gemini-maoer-21-shangxiawen-diushi.png", "21-上下文丢失.png"),
    ("gemini-maoer-22-moxing-huanjue.png", "22-模型幻觉.png"),
    ("gemini-maoer-23-sikao-zhong.png", "23-思考中.png"),
    ("gemini-maoer-24-shuchu-beijieduan.png", "24-输出被截断.png"),
    ("gemini-maoer-25-fengkuang-chongshi.png", "25-疯狂重试.png"),
    ("gemini-maoer-26-token-yongwanle.png", "26-Token用完了.png"),
    ("gemini-maoer-27-gongju-diaoyong-shibai.png", "27-工具调用失败.png"),
    ("gemini-maoer-28-zhengzai-yasuo-shangxiawen.png", "28-正在压缩上下文.png"),
    ("gemini-maoer-29-xunhuan-diaoyong.png", "29-循环调用.png"),
    ("gemini-maoer-30-dengdai-queren.png", "30-等待确认.png"),
    ("gemini-maoer-31-zaoan.png", "31-早安.png"),
    ("gemini-maoer-32-ganlu-zhong.png", "32-赶路中.png"),
    ("gemini-maoer-33-ganbei.png", "33-干杯.png"),
    ("gemini-maoer-34-haoleng.png", "34-好冷.png"),
    ("gemini-maoer-35-xiexie.png", "35-谢谢.png"),
    ("gemini-maoer-36-kuaidi-daole.png", "36-快递到了.png"),
    ("gemini-maoer-37-tangping.png", "37-躺平.png"),
    ("gemini-maoer-38-moyu.png", "38-摸鱼.png"),
    ("gemini-maoer-39-xiayu-la.png", "39-下雨啦.png"),
    ("gemini-maoer-40-meidian-le.png", "40-没电了.png"),
    ("gemini-maoer-41-tietie.png", "41-贴贴.png"),
    ("gemini-maoer-42-shengri-kuaile.png", "42-生日快乐.png"),
]

PACK_README = (
    "Gemini 像素猫耳表情包（全 42 张）\n"
    "==============================\n"
    "规格：512x512 透明背景 PNG 原图（无水印）\n"
    "来源：蓝色大肥鱼档案馆 · https://fisharchive.cc/\n"
    "说明：非商业使用；欢迎在日常聊天、二创与养鱼折腾中取用。\n"
)


def _write_entry(archive: zipfile.ZipFile, arcname: str, data: bytes, compress_type: int) -> None:
    info = zipfile.ZipInfo(filename=arcname, date_time=FIXED_ZIP_TIME)
    info.compress_type = compress_type
    info.external_attr = 0o644 << 16
    archive.writestr(info, data)


def build_gemini_maoer_pack() -> Path:
    PACKS_DIR.mkdir(parents=True, exist_ok=True)
    target = PACKS_DIR / "gemini-maoer-pixel-stickers.zip"
    tmp = target.with_name(target.name + ".tmp")
    folder = "Gemini像素猫耳表情包"

    with zipfile.ZipFile(tmp, "w") as archive:
        _write_entry(
            archive,
            f"{folder}/说明.txt",
            PACK_README.encode("utf-8"),
            zipfile.ZIP_DEFLATED,
        )
        for media_name, display_name in GEMINI_MAOER_FILES:
            source = MEDIA_DIR / media_name
            if not source.is_file():
                raise FileNotFoundError(f"缺少原图文件：{source}")
            # PNG 已自带压缩，使用 ZIP_DEFLATED 兼顾体积与兼容性
            _write_entry(
                archive,
                f"{folder}/{display_name}",
                source.read_bytes(),
                zipfile.ZIP_DEFLATED,
            )

    os.replace(tmp, target)
    return target


def main() -> int:
    target = build_gemini_maoer_pack()
    size_mb = target.stat().st_size / (1024 * 1024)
    print(f"Built {target.relative_to(ROOT).as_posix()} ({len(GEMINI_MAOER_FILES)} stickers, {size_mb:.2f} MB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
