from ctypes.wintypes import tagPOINT
import shutil
import zipfile
import sys
import os
from zipfile import ZipFile
import re

def eprint(*args, **kwargs):
    print(*args, file=sys.stderr, **kwargs)

def extractName(file_name):
    test_split_list = ['Vol', 'vol', 'Chapter', 'chapter']    
    for split_member in test_split_list:
        if split_member in file_name:
            file_name = file_name.split(split_member)[0]
            break
    file_name = file_name.rstrip(" .-1234567890")
    return file_name

def openZip(path):
    pass

def atoi(text):
    return int(text) if text.isdigit() else text

def natural_keys(text):
    '''
    alist.sort(key=natural_keys) sorts in human order
    http://nedbatchelder.com/blog/200712/human_sorting.html
    (See Toothy's implementation in the comments)
    '''
    return [ atoi(c) for c in re.split(r'(\d+)', text) ]


# We assume:
# all cbz are full of zero-padded numbered files in order (e.g. 001, 002, 003, 004)

if __name__ == '__main__':
    
    if "win32" in sys.platform:
        sep = '\\'
    else:
        sep = '/'
        
    cwd = sys.argv[0][:sys.argv[0].rindex(sep)]
    
    in_dir   = cwd + sep + 'input'
    out_dir  = cwd + sep + 'output'
    temp_dir = out_dir + sep + 'temp'
    
    #get list of files in inDir
    in_files = os.listdir(in_dir)
    in_files.sort(key=natural_keys)
    
    out_zip_name = extractName(in_files[0]) #or alternatively just ask for user input?
    out_zip_fname = out_dir + sep + out_zip_name + ' (merged).cbz'
    
    if os.path.exists(temp_dir):
       shutil.rmtree(temp_dir) 
    else:
        os.makedirs(temp_dir)    
    
    # Extract all files from zips to ...\temp\1, ...\temp\2, etc.
    # Verify with user that the order is correct 

    in_zip_count = 1
    total_file_count = 0
    
    print("Input order:")
    for in_file in in_files:
        print("    {}".format(in_file))
        
    #blah = input("is this correct? (y/n) ")
        
    for in_file in in_files:
        with ZipFile(in_dir + sep + in_file, 'r') as in_zip:
            #zip_file_list = in_zip.namelist()
            total_file_count += len(in_zip.namelist())
            in_zip.extractall(path=(temp_dir + sep + str(in_zip_count).zfill(3))) #hardcoded to support up to 999 zips...               
            in_zip_count += 1
            
    
                  
    # Rename files 
    digit_count = len(str(total_file_count))
    
    out_folder_list = [x[0] for x in os.walk(temp_dir)][1:]
    
    last_fname = None
    f_ext = None
    file_count = 0
    for out_folder in out_folder_list:     
        #print(out_folder.split(sep)[-1])
        for file_name in os.listdir(out_folder):
            last_fname = file_name
            orig_fname = file_name
            if f_ext is None: f_ext = '.' + file_name.split('.')[1]

            new_fname = str(file_count).zfill(digit_count) + f_ext

            print("Renaming {} -> {}".format(file_name, new_fname))
                
            #if new_fname != file_name: os.rename(out_folder + sep + file_name, out_folder + sep + new_fname) BUGGED!
            os.rename(out_folder + sep + file_name, temp_dir + sep + new_fname)
            file_count += 1
            if new_fname != orig_fname:
                pass
                #print("    {} -> {}".format(orig_fname, new_fname))
            else:
                pass
                #print("    {}".format(orig_fname))
        pass            
        last_fname_prev_dir = new_fname
    
    # Validation
    # Go through all files in ...\temp, compare with a reference zero-padded list
    # Assumes reading in alphabetically
    fnames = os.listdir(temp_dir)
    fnames = [x for x in fnames if '.' in x]
    len_fnames = len(fnames)
    
    if( len_fnames != file_count):
        eprint("Total extracted files does not match (should not happen)")
    
    
    for i in range(len_fnames):
        ref_name = str(i).zfill(digit_count) + f_ext
        if fnames[i] != ref_name:
            eprint("Unexpected file name (expected {}, was {})".format(ref_name, fnames[i]))    


    # Pack up all files and go home
    print("Zipping...")
    with ZipFile(out_zip_fname, 'w') as out_zip:
        for fname in fnames:
            out_zip.write(temp_dir + sep + fname)
            
    # Check to see if the zip file is created
    if os.path.exists(out_zip_fname):
        pass
        #print("Output zip file created")
    else:
       eprint("Output zip not created")
       
    shutil.rmtree(temp_dir)
        
    print("All done :)")
    
                
            

    
