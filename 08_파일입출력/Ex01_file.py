import os
print(os.getcwd())

print(os.listdir('.')) # . : ~
print(os.listdir('..')) # .. : ~
print(len(os.listdir('..'))) # .. : ~

def filetype(fpath):
    print(fpath, end='')
    if os.path.isfile(fpath):
        print('File')
    else:
        print('Directory')

flist = os.listdir('.')
for fname in flist:
    # print(fname)
    filetype(fname)

#filetype()

import shutil
shutil.copy('a.txt', 'b.txt')

# os.rename('b.txt', 'c.txt')
os.rename('a.txt', 'folder/f.txt')

# os.remove('d.txt')

# shutil.rmtree('folder')