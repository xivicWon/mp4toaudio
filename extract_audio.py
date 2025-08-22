# extract_audio.py
from moviepy.editor import VideoFileClip

input_file = "input.mp4"
output_file = "output.mp3"

video = VideoFileClip(input_file)
video.audio.write_audiofile(output_file)

print(f"음성 추출 완료: {output_file}")