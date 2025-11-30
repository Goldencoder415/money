def no_notes(a):
  Q = [5000,1000,500,100,75,50,20,10]
  g = 0
  for i in range(8):
    f=  Q[i]
    g = a//f
    print("Notes of {} = {}".format(f, g))
    a = a%f

amount = int(input("Enter Total Amount:"))
no_notes(amount)
