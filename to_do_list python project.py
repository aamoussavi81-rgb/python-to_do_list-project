import csv

to_do_list=['python_learning','do_projects','networkplus_learning']
first_work='python_learning'
first_work_status='finished'
second_work='do_projects'
second_work_status='in_progress'
third_work_status='yek_hafte'
third_work='networkplus_learning'
to_do_list.append('do_more_projects')
to_do_list.remove('python_learning')
def check_process():
    if first_work_status=='finished':
        print('wow you nailed it')
    elif third_work=='finished':
        print('yad migiri')
    else:
        pass
    
    
class task():
    def python_learning(self,name='python_learning',first_olaviat='bala'):
        self.name=name
        self.first_olaviat=first_olaviat
    def do_projects(self,name='do_projects',second_olaviat='motevaset'):
        self.name=name
        self.second_olaviat=second_olaviat
    def networkplus_learning(self,name='networkplus_learning',third_olaviat='payin'):
        self.name=name
        self.third_olaviat=third_olaviat
        print('object is created')
        print(f'kare aval{self.name} ke {self.first_olaviat} hast')
        print(f' kare dovom{self.name} ke {self.second_olaviat} hast')
        print(f'kare sevom{self.name} ke{self.third_olaviat} hast')
class to_do_list():
    def python_learning(self,status1='finished',zaman_yadgiri1='do_hafte'):
        self.status1=status1
        self.zaman_yadgiri1=zaman_yadgiri1
    def do_projects(self,status2='in_progress',zaman_yadgiri2='bedone_zaman'):
        self.status2=status2
        self.zaman_yadgiri2=zaman_yadgiri2
    def networkplus_learning(self,status3='start_soon',zaman_yadgiri3='zaman_yadgiri'):
        self.status3=status3
        self.zaman_yadgiri3='yek_hafte'
        print('second object is created')
        print(f'python_learning {self.status1} va toye {self.zaman_yadgiri1}')
        print(f'do_projects {self.status2} va {self.zaman_yadgiri2} hast')
        print(f'networkplus will {self.status3} toye {self.zaman_yadgiri3}jame') 
    def save_csv(self):
        with open('tasks.csv','w',newline='',encoding='utf-8') as f:
            w=csv.writer(f)
            w.writerow(['work','status','zaman_yadgiri'])
            w.writerow(['python_learning',self.status1,self.zaman_yadgiri1])
            w.writerow(['do_projects',self.status2,self.zaman_yadgiri2])
            w.writerow(['networkplus_learning',self.status3,self.zaman_yadgiri3])
    def read_csv(self):
        with open('tasks.csv','r',encoding='utf-8') as f:
            for row in csv.reader(f):
                print(row)
check_process()
my_task=task()
my_task.python_learning()
my_task.do_projects()
my_task.networkplus_learning()
my_to_do_list=to_do_list()
my_to_do_list.python_learning()
my_to_do_list.do_projects()
my_to_do_list.networkplus_learning()
my_to_do_list.save_csv()
my_to_do_list.read_csv()




            
            

    
        

        
            
            

    

    
        
        

