#  wap to fill in a letter template given below with name and date 
letter='''Dear <|name|>,
you are selected!
<|Date|>'''
print(letter.replace("<|name|>","Flourence").replace("<|Date|>","10 JUly 2026"))

