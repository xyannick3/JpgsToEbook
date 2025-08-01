# Script to convert Jpgs to Ebook

### Description 

This script is meant to solve the issue of documents being given in the format of a series of jpg sorted in the lexicographical order which is not compatible nor practical to read on reading tablets which usually use PDF or EPUB files. 


### Usage

To use the script you have to use the terminal as follow : 

`python JpgToEbook.py [input directory] [output file] [options]`

`[output file]` must indicate the desired file format by its prefix : 
- `.pdf` for pdf files.
- `.epub` for epub files.

To have more information about `[options]` you may type : 

`python JpgToEbook.py -h`

This will return additional informations about the options you can use. The options are directly related to some of the options available to `ebook-convert`

### How does it work

1. The script recovers the addresses of all the  images in the input directory (non recursively) then sorts them in lexicographical order. 

2. The script creates an `.xhtml` file which refers to all the images. 

3. The script uses `ebook-convert` to convert the `x.html` file into the desired output file, as well as applying the metadata using the optional parameters. For more information about `ebook-convert`'s working I advise reading the [documentation](https://manual.calibre-ebook.com/generated/en/ebook-convert.html). 

4. The script removes the `.xhtml` file.




### Requirements : 
Calibre must be installed 