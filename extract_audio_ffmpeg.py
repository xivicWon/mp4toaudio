# extract_audio_ffmpeg.py
import ffmpeg

input_file = "input.mp4"
output_file = "output.mp3"

ffmpeg.input(input_file).output(output_file, vn=None).run()
print(f"음성 추출 완료: {output_file}")
