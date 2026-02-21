# -------------------------------STRING=======================
# A old powerful varsatile module
# import string

##1.1 String:Text Constants and Templates
### 1.1.1 String Function
# import string
# newS = 'First string in this page '

# print(newS)
# print(string.capwords(newS))
# print(string.ascii_lowercase)

### 1.1.2 Templates
# import string

# dic = {"key": "value"}

# tem = string.Template(
#     """
#     Variable       :$key
#     Escape         :$$
#     Varable on text:${key}
#     """
# )
# print("TEMPLATE:", tem.substitute(dic))

# sem = '''
#     Variable       :%(key)
#     Escape         :%%
#     Varable on text:%(key)
# '''
# print("INTERPOLATION:", sem % dic)
# sem = """
#     Variable       :{key}
#     Escape         :{{}}
#     Varable on text:{key}s
# """
# print("FORMAT", sem.format(**dic))

#### whwn you don't want to add missing use
# import string

# dic = {"key": "value"}

# tem = string.Template(
#     """
#     Variable       :$key
#     Escape         :$$
#     Varable on text:${key}
#     missing is     :$missing
#     """
# )
# print("TEMPLATE:", tem.safe_substitute(dic))


###1.1.3 Advance Template
# import string

# class Templatety(string.Template):
#     delimiter = '%'
#     idpattern = '[a-z]+ [a=z]+'

# template_text = '''
# Delimeter : %%
# Replaced  : %with_underscore
# Ignored   : %notunderscored
# '''
# d = {
#     'with_underscore':'replaced',
#     'notunderscored':'not replaced'
# }

# t = Templatety(template_text)
# print('Modified ID Pattern')
# print(t.safe_substitute(d))

###1.1.4 = Formatter the use of format in string

# ### 1.1.5 Constants
# import inspect
# import string


# def true_str(value):
#     return isinstance(value, str)
# for name, value in inspect.getmembers(string, true_str):
#     if name.startswith('_'):
#         continue
#     print('%s=%r\n' % (name, value))

##  testing 1.1

# import string
# import json
# details = {"firstname":"markson","lastname":"benson"}
# file4 =  "n9n.json"
# with open(file4, "r") as tray:
#     contsent = tray.read()
# # print(contsent)

# seti = []

# seti.append(contsent)
# if contsent in seti:
#     print("All in seti")
#     print(seti)
# else:
#     print("Not in seti")

# t= string.Template(
#     '''
#     title: $title
#     desc: $description
#     scheme: $$schema
#     '''
# )

# # print(t.safe_substitute(contsent))


# 1.2 ----------------------------------TEXTWRAP--------------
### use to format text output see more below

sampleText = """
The textwrap module can be used to format text for output in
situations where pretty-printing is desired. It offers
programmatic functionality similar to the paragraph wrapping
or filling features found in many text editors.
"""
# #1.2.2 Filling Paragraphs
# import textwrap
# print(textwrap.fill(sampleText, width=50))

# #1.2.3 Removing Existing Indentation
# import textwrap
# dedentedText = textwrap.dedent(sampleText)
# print(dedentedText)

# # 1.2.5 Identing Blocks
# import textwrap
# solved = textwrap.fill(dedentedText, width=60)
# final = textwrap.indent(solved,">> ")
# final += "\n\n Solved problems more are to slove"
# print(final)

#1.2.6 Hanging Indents
# import textwrap
# print(textwrap.fill(sampleText,subsequent_indent=' '*5, width=40))

# #1.2.7 Truncating Long Text
# import textwrap
# short= textwrap.shorten(sampleText, 60,placeholder=' .....')
# text = f'''
# Short text review
# {short}
# '''
# print(text)

##1.3 re. REGEX TOOLS 

# 1.3.1 Finding Patterns in Text

# import re
# import string
# pattern = 'This'
sentence = "Well this is the Main Problem. and This friend of my is so mad"

# check = re.search(pattern, sentence)
# b = check.start()
# e = check.end()

# print(f"found item ({check.re.pattern})  began from {b} and ended at ended at {e}")

## 1.3.2 Compiling Experssions 
# --------------------------
# import re
# regix = [
#     re.compile(p)
#     for p in ['this','that']
# ]
# print('Text: {!r}'.format(sentence))

# for reg in regix:
#     print('finding ({})'.format(reg.pattern))
    
#     if reg.search(sentence):
#         print("found")
#     else:
#         print(" not found ")

##1.3.3 Multiple Matches 
# import re
# for i in re.findall('for',sampleText):
#     print(i, end=' ')
# import re 
# for i in re.finditer('text',sampleText):
#     s = i.start()
#     e=i.end()
#     print(f" \n {s}:{e} = {sampleText[s:e]}")

#---------------------------------

# 1.4 Difflib:Compare Sequences
text1="""
Lorem ipsum dolor sit amet, consectetuer adipiscing
elit. Integer eu lacus accumsan arcu fermentum euismod. Donec
pulvinar porttitor tellus. Aliquam venenatis. Donec facilisis
pharetra tortor. In nec mauris eget magna consequat
convalis. Nam sed sem vitae odio pellentesque interdum. Sed
consequat viverra nisl. Suspendisse arcu metus, blandit quis,
rhoncus ac, pharetra eget, velit. Mauris urna. Morbi nonummy
molestie orci. Praesent nisi elit, fringilla ac, suscipit non,
tristique vel, mauris. Curabitur vel lorem id nisl porta
adipiscing. Suspendisse eu lectus. In nunc. Duis vulputate
tristique enim. Donec quis lectus a justo imperdiet tempus.
"""
text1_line = text1.splitlines()
text2="""
Lorem ipsum dolor sit amet, consectetuer adipiscing
elit. Integer eu lacus accumsan arcu fermentum euismod. Donec
pulvinar, porttitor tellus. Aliquam venenatis. Donec facilisis
pharetra tortor. In nec mauris eget magna consequat
convalis. Nam cras vitae mi vitae odio pellentesque interdum. Sed
consequat viverra nisl. Suspendisse arcu metus, blandit quis,
rhoncus ac, pharetra eget, velit. Mauris urna. Morbi nonummy
molestie orci. Praesent nisi elit, fringilla ac, suscipit non,
tristique vel, mauris. Curabitur vel lorem id nisl porta
adipiscing. Duis vulputate tristique enim. Donec quis lectus a
justo imperdiet tempus. Suspendisse eu lectus. In nunc.
"""
text2_lines =text2.splitlines()

#1.4.1 Comparing Bodies of Text
# import difflib
# D = difflib.Differ()
# dif =D.compare(text1_line,text2_lines)
# print('\n'.join(dif))

# 1.4.1.1 other Output Formats

# import difflib
# diff =difflib.unified_diff(
#     text1_line,
#     text2_lines,
#     lineterm='',
# )
# print('\n'.join(list(diff)))

## 1.4.2 Junk Data
from difflib import SequenceMatcher


