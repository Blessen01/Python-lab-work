# Using slicing add ly at the end or ing at the end

st=input("Enter the String:")
length=len(st)
if length>2:
    if st[-3:]=="ing":
        st=st+"ly"
    else:
        st=st+"ing"
  print("New Word:",st)