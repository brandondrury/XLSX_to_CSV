


# import required libraries 

try: 
	import openpyxl 
except:
	print ("openpyxl   library is not installed")
	exit()


try: 
	import csv 
except:
	print ("csv   library is not installed")
	exit()


try: 
	import pandas as pd 
except:
	print ("pandas library is not installed")
	exit()


try: 
	import re
except:
	print ("re  library is not installed")
	exit()
  

try: 
	import glob, os, shutil, sys
except:
	print ("glob, os, shutil, sys  library is not installed")
	exit()



while True:
    try:
        File = sys.argv[1]
       # print(File, " is File")
        break
    except:
        print("File is not defined")
        exit()


Debug = 0


FileName = os.path.basename(File)

#Directory = os.path.join( os.path.dirname( CurrentDirectory), '' )

split_tup = []
split_tup = os.path.splitext(FileName)
FileNameBase = split_tup[0]
FileExtension = split_tup[1]
NewFileName = FileNameBase + ".csv"

#print(split_tup[0], " is splitup0")


# input excel file path
inputExcelFile = File

# Reading an excel file
excelFile = pd.read_excel (inputExcelFile)

# Converting excel file into CSV file
excelFile.to_csv (NewFileName, index = None, header=True)

# Reading and Converting the output csv file into a dataframe object
#dataframeObject = pd.DataFrame(pd.read_csv( NewFileName )  )

print(NewFileName ," Created.")

# Displaying the dataframe object
#dataframeObject