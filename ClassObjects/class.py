class Student:
    College_Name = 'Nutan College OF Engineering'
    
    def __init__(self , name , marks):
        self.name = name 
        self.marks = marks
        
    def printMarks(self):
        sum1 = sum(self.marks)
        print(f"Student {self.name} has {int(sum1/3)}")
        
        
        
    
    
if __name__ == '__main__':
    
    s1 = Student("Om" , [43 , 43, 53])
    
    s2 = Student("Ritesh" , 80)
    s3 = Student("Devendra" , 90)
    
    
    s1.printMarks()
    
        
    
        