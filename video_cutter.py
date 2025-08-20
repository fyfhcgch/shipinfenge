#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
视频切割工具
支持两种分割模式：
1. 将指定的MP4视频文件平均切割为用户自定义数量的等长视频片段
2. 按照用户设定的任意时间比例或具体时长参数，将MP4视频文件分割为多个自定义长度的视频片段
"""

import os
import sys
import argparse
from typing import List, Tuple


def get_video_duration(video_path: str) -> float:
    """
    获取视频时长（秒）
    """
    try:
        import cv2
        cap = cv2.VideoCapture(video_path)
        fps = cap.get(cv2.CAP_PROP_FPS)
        frame_count = cap.get(cv2.CAP_PROP_FRAME_COUNT)
        duration = frame_count / fps
        cap.release()
        return duration
    except Exception as e:
        print(f"无法获取视频信息: {e}")
        return 0.0


def split_video_equal_parts(video_path: str, num_parts: int, output_dir: str):
    """
    将视频平均分割为指定数量的等长片段
    """
    try:
        import cv2
        # 创建输出目录
        os.makedirs(output_dir, exist_ok=True)
        
        # 获取视频信息
        cap = cv2.VideoCapture(video_path)
        fps = cap.get(cv2.CAP_PROP_FPS)
        frame_count = cap.get(cv2.CAP_PROP_FRAME_COUNT)
        duration = frame_count / fps
        
        # 计算每个片段的时长
        part_duration = duration / num_parts
        
        # 分割视频
        for i in range(num_parts):
            start_time = i * part_duration
            end_time = (i + 1) * part_duration
            
            # 输出文件路径
            filename = os.path.splitext(os.path.basename(video_path))[0]
            output_path = os.path.join(output_dir, f"{filename}_part_{i+1:02d}.mp4")
            
            # 使用ffmpeg切割视频
            cmd = f"ffmpeg -i \"{video_path}\" -ss {start_time} -t {part_duration} -c copy \"{output_path}\" -y"
            os.system(cmd)
            
            print(f"已创建片段: {output_path}")
        
        cap.release()
        print(f"视频已成功分割为 {num_parts} 个等长片段")
        
    except Exception as e:
        print(f"分割视频时出错: {e}")


def split_video_custom_parts(video_path: str, time_points: List[float], output_dir: str):
    """
    按照自定义时间点分割视频
    time_points: 时间点列表（秒），例如 [0, 30, 60, 120] 将创建3个片段
    """
    try:
        # 创建输出目录
        os.makedirs(output_dir, exist_ok=True)
        
        # 获取视频信息
        duration = get_video_duration(video_path)
        
        # 验证时间点
        if not time_points:
            print("时间点列表不能为空")
            return
            
        if time_points[0] != 0:
            time_points.insert(0, 0)
            
        if time_points[-1] < duration:
            time_points.append(duration)
            
        # 分割视频
        for i in range(len(time_points) - 1):
            start_time = time_points[i]
            end_time = time_points[i + 1]
            part_duration = end_time - start_time
            
            # 检查时间有效性
            if start_time >= duration or end_time > duration or start_time >= end_time:
                print(f"无效的时间范围: {start_time} - {end_time}")
                continue
            
            # 输出文件路径
            filename = os.path.splitext(os.path.basename(video_path))[0]
            output_path = os.path.join(output_dir, f"{filename}_segment_{i+1:02d}.mp4")
            
            # 使用ffmpeg切割视频
            cmd = f"ffmpeg -i \"{video_path}\" -ss {start_time} -t {part_duration} -c copy \"{output_path}\" -y"
            os.system(cmd)
            
            print(f"已创建片段: {output_path}")
        
        print(f"视频已成功按自定义时间点分割")
        
    except Exception as e:
        print(f"分割视频时出错: {e}")


def time_str_to_seconds(time_str: str) -> float:
    """
    将时间字符串转换为秒数
    支持格式: "HH:MM:SS", "MM:SS", "SS"
    """
    try:
        parts = time_str.split(':')
        if len(parts) == 3:
            h, m, s = parts
            return int(h) * 3600 + int(m) * 60 + float(s)
        elif len(parts) == 2:
            m, s = parts
            return int(m) * 60 + float(s)
        else:
            return float(time_str)
    except:
        return 0.0


def main():
    parser = argparse.ArgumentParser(description='视频切割工具')
    parser.add_argument('video_path', help='输入视频文件路径')
    parser.add_argument('-o', '--output', default='./output', help='输出目录，默认为 ./output')
    
    # 两种模式互斥
    mode_group = parser.add_mutually_exclusive_group(required=True)
    mode_group.add_argument('-n', '--num-parts', type=int, help='等长分割的片段数量')
    mode_group.add_argument('-t', '--time-points', nargs='+', help='自定义时间点（秒或 HH:MM:SS 格式）')
    
    args = parser.parse_args()
    
    # 检查输入文件
    if not os.path.exists(args.video_path):
        print(f"错误: 文件 {args.video_path} 不存在")
        sys.exit(1)
    
    # 检查是否为MP4文件
    if not args.video_path.lower().endswith('.mp4'):
        print(f"警告: 输入文件可能不是MP4格式")
    
    # 执行分割
    if args.num_parts:
        # 等长分割模式
        if args.num_parts <= 0:
            print("错误: 片段数量必须大于0")
            sys.exit(1)
        split_video_equal_parts(args.video_path, args.num_parts, args.output)
    elif args.time_points:
        # 自定义时间点分割模式
        time_points = [time_str_to_seconds(t) for t in args.time_points]
        split_video_custom_parts(args.video_path, time_points, args.output)


if __name__ == "__main__":
    main()