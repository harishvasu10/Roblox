import os,glob
from PIL import Image
O=os.environ['LOCALAPPDATA']+'/Roblox/Versions/version-f5b76192db064e09/content/bubbleboy/'
for f in glob.glob(os.environ['TEMP']+'/bf1_*.raw'): Image.frombytes('RGB',(1024,1024),open(f,'rb').read()).save(O+os.path.basename(f)[:-4].replace('bf1_','bf2_')+'.png')
print('saved')
