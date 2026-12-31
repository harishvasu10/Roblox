"""python eh_grab.py : test of a fast lossless picture of the edit view: CaptureService -> EditableImage -> zstd -> base64 -> here"""
import time, sys, base64
from studio import Studio
sys.stdout.reconfigure(encoding="utf-8"); s = Studio()
CODE = '''local C=game:GetService("CaptureService") local A=game:GetService("AssetService") local E=game:GetService("EncodingService") local t0=os.clock() local id
local ok,e=pcall(function() C:CaptureScreenshot(function(x) id=x end) end) if not ok then return "capture: "..tostring(e) end
while not id and os.clock()-t0<8 do task.wait() end if not id then return "no picture came" end local t1=os.clock()
local ok2,im=pcall(function() return A:CreateEditableImageAsync(Content.fromUri(tostring(id))) end) if not ok2 then return "image "..tostring(id).." : "..tostring(im) end local t2=os.clock()
local b=im:ReadPixelsBuffer(Vector2.zero,im.Size) local t3=os.clock() local z=E:CompressBuffer(b,Enum.CompressionAlgorithm.Zstd,1) local t4=os.clock() local q=buffer.tostring(E:Base64Encode(z)) local sz=im.Size im:Destroy()
shared.pic=q return string.format("ok %s capture %.2f open %.2f read %.2f zstd %.2f b64 %.2f length %d",tostring(sz),t1-t0,t2-t1,t3-t2,t4-t3,os.clock()-t4,#q)'''
for _ in range(3): t = time.time(); print(s.luau(CODE)[:700], "| all", round(time.time() - t, 2), flush=True)
t = time.time(); r = s.luau("return shared.pic or 'none'"); print("transfer", len(r), round(time.time() - t, 2), r[:60]); s.close()
