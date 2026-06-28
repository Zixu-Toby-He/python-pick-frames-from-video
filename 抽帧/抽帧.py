#!/usr/bin/env python3
"""
随机抽取视频帧脚本
从指定的视频文件中随机抽取指定数量的帧，并保存为图片文件。
"""


import os
import sys
import random
import pathlib

import cv2

def 随机抽帧(视频路径: pathlib.Path, 抽取帧数:int = 10, 输出路径:pathlib.Path = pathlib.Path("./frames")):
	"""
	从视频中随机抽取不重复的帧并保存为图片

	参数:
		video_path: 视频文件路径
		num_frames: 要抽取的帧数
		output_dir: 保存图片的目录
	"""
	# 检查视频文件是否存在
	if not os.path.exists(视频路径):
		print("错误：视频文件不存在：{}。".format(视频路径))
		return False

	# 创建输出目录
	os.makedirs(输出路径, exist_ok=True)

	# 打开视频
	视频读取对象 = cv2.VideoCapture(视频路径)
	if not 视频读取对象.isOpened():
		print("错误：无法打开视频文件：{}。".format(视频路径))
		return False

	# 获取总帧数
	总帧数 = int(视频读取对象.get(cv2.CAP_PROP_FRAME_COUNT))
	fps = 视频读取对象.get(cv2.CAP_PROP_FPS)

	print("视频时长信息：{} 帧 * {:.2f} 秒/帧 = {:.2f} 秒".format(总帧数, fps, 总帧数 / fps))
	print(f"视频总帧数: {总帧数}")
	print(f"视频帧率: {fps:.2f} FPS")
	print(f"视频时长: {总帧数 / fps:.2f} 秒")

	# 检查请求的帧数是否超过总帧数
	if 抽取帧数 > 总帧数:
		print("警告：请求抽取 {} 帧，但视频只有 {} 帧。将抽取所有帧。".format(抽取帧数, 总帧数))
		抽取帧数 = 总帧数
		抽取帧号 = range(总帧数)
	else:
		# 随机选择不重复的帧索引
		抽取帧号 = random.sample(range(总帧数), 抽取帧数)
		抽取帧号.sort(key = lambda x:-x)  # 排序以便顺序读取时更高效（可选）

	print("随机抽取的帧索引: {}".format(抽取帧号[::-1]))

	saved_count = 0
	current_index = 0
	next_idx = 抽取帧号[-1]

	目标帧号 = 抽取帧号.pop()
	for 当前序号 in range(总帧数):
		ret, 帧 = 视频读取对象.read()
		if (not(ret)):
			break  # 视频结束
		if (目标帧号 == 当前序号):
			图片路径 = 输出路径 / ("frame_{:04d}.jpg".format(当前序号))
			图片路径.write_bytes(cv2.imencode(".jpg", 帧)[1])
			print("已保存：{}".format(图片路径))
			try:
				目标帧号 = 抽取帧号.pop()
			except:
				print("输出完成！已保存到目录：{}".format(输出路径))
				break
		else:
			continue
	视频读取对象.release()
	return True

if __name__ == "__main__":
	当前路径 = pathlib.Path(__file__).parent

	视频文件路径 = 当前路径 / "sample_video.mp4"
	抽取帧数 = 10

	success = 随机抽帧(视频文件路径, 抽取帧数)

	sys.exit(0 if success else 1)