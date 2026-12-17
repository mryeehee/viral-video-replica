#!/usr/bin/env python3
"""短视频复刻成本估算器。

根据分镜配置估算 WorkBuddy 内调用 Miora 的积分消耗，用于生成前的预算核对。
定价参考（以实际账户为准）：AI 图片≈6 积分/张，5 秒 AI 视频≈60 积分/条，
大语言模型(h4)与剪辑拼接=0。

用法:
    python cost_estimator.py --shots 5 --video-shots 4 --image-shots 4 --video-seconds 5
    python cost_estimator.py --shots 5 --video-shots 4 --image-shots 4 --budget 300
"""

import argparse

IMAGE_COST = 6          # 积分/张
VIDEO_COST_PER_5S = 60  # 积分/5秒
LLM_COST = 0            # h4 免费
EDIT_COST = 0           # 剪辑拼接免费


def estimate(video_shots, image_shots, video_seconds):
    image_total = image_shots * IMAGE_COST
    video_units = video_seconds / 5.0
    video_total = video_shots * video_units * VIDEO_COST_PER_5S
    total = image_total + video_total + LLM_COST + EDIT_COST
    return {
        "图片": (image_shots, IMAGE_COST, image_total),
        "视频": (video_shots, f"≈{video_units:g}×5s", video_total),
        "总计": total,
    }


def main():
    parser = argparse.ArgumentParser(description="短视频复刻成本估算器")
    parser.add_argument("--shots", type=int, default=5, help="分镜总数")
    parser.add_argument("--video-shots", type=int, default=None, help="生成视频的镜头数(默认=镜头数-1)")
    parser.add_argument("--image-shots", type=int, default=None, help="生成图片的镜头数(默认=镜头数)")
    parser.add_argument("--video-seconds", type=float, default=5.0, help="每条视频时长(秒)")
    parser.add_argument("--budget", type=int, default=None, help="预算/积分上限，用于校验")
    args = parser.parse_args()

    video_shots = args.video_shots if args.video_shots is not None else max(args.shots - 1, 0)
    image_shots = args.image_shots if args.image_shots is not None else args.shots

    r = estimate(video_shots, image_shots, args.video_seconds)
    print("=== 短视频复刻成本估算 ===")
    print(f"分镜总数: {args.shots} | 视频镜: {video_shots} | 图片镜: {image_shots} | 单镜时长: {args.video_seconds}s\n")
    print(f"{'项目':<8}{'数量':<12}{'单价':<14}{'小计(积分)'}")
    print("-" * 46)
    for key in ("图片", "视频"):
        qty, unit, sub = r[key]
        print(f"{key:<8}{str(qty):<12}{str(unit):<14}{sub}")
    print("-" * 46)
    print(f"总计 ≈ {r['总计']} 积分")
    print("注：定价为参考值，以实际账户为准；可在 WorkBuddy 网页端查看积分明细。")
    if args.budget is not None:
        if r["总计"] > args.budget:
            print(f"⚠ 超预算：预计 {r['总计']} > 上限 {args.budget}。建议先跑 prompt-only 审提示词，或仅关键镜生成。")
        else:
            print(f"✓ 预算内：预计 {r['总计']} ≤ 上限 {args.budget}。")


if __name__ == "__main__":
    main()
