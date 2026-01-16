import json
import os
# import inspect
# print(inspect.getsource(os.path.join))


class TodoStorage:
    def __init__(self,filepath="data/todos.json"):
        self.filepath = filepath
        print(self.filepath)
    
    def load_todos(self):
        """从json文件加载所有待办事项"""
        #检查文件是否存在
        if not os.path.exists(self.filepath):
            return [] 
        try:
            #打开文件并读取json
            with open(self.filepath,'r',encoding='utf-8') as f:
                data = json.load(f)
                # print(f"{f}")  #打印f是什么？是文件
                # print(data) #文件的具体内容是什么？
                return data
        except json.JSONDecodeError:
            #如果文件内容不是有效的json，返回空列表
            return []
        
        
    def save_todos(self,todos):
        """保存待办事项列表到json文件
        ：param todos：待办事项列表
        ：return 成功返回ture，失败返回false

        详细思路：
        1.函数的目标：将todos列表保存到self.filepath指定的json文件中
        2.步骤：
        a 确保self.filepath所在的目录存在，如果不存在则创建
        b 打开self.filepath文件 写入模式
        c 使用json.dump将todos写入文件
        d 关闭文件，使用with语句自动关闭
        e 返回true表示成功。
        3.考虑异常：如果过程中出现任何问题，返回false。

        注意：需要“明确”知道即可，不需“深刻”知道，深刻知道的形式比如：
        1.json序列化的完整原理
        2.文件系统的块大小
        3.操作系统缓存机制
        4.磁盘写入的原子性
        这些属于过度深刻了。
        我们应该是：应用级理解，不是“系统级理解”
        """
        #1.创建目录，如果不存在：
        # print(f"dirname是什么：{os.path.dirname(self.filepath)}")
       
        try:
             #这里是：列出目录表看是否有这个json文件，如果有就 
            folder_path = os.path.dirname(self.filepath)
            print(f"dirname到底是什么：{folder_path}")
            print(f"folder_path具体是什么：{os.listdir(folder_path)}")
            os.makedirs(os.path.dirname(self.filepath),exist_ok=True)
            with open(self.filepath,'w',encoding='utf-8') as f:
                json.dump(todos,f,ensure_ascii=False,indent=2)
                return True
        except Exception as e:
            print(f"保存失败：{e}")
            return False
        
        

    
        
if __name__ == "__main__":
    print(f"__name__到底是什么：{__name__}")
    storage = TodoStorage()
    todos = storage.load_todos()
    # print(todos)
    # print(f"加载的任务数量：{len(todos)}")
    # print(f"任务内容：{todos}")
    print(f"当前任务数：{len(todos)}")
    # result = storage.save_todos(todos)
    # print(f"加载：{result}")

    # new_task = {"id":"1","task":"购物"}
    # todos.append(new_task)
    # result = storage.save_todos(todos) #传入列表
    # print(f"保存结果：{result}")

    # #重新加载
    # todos = storage.load_todos()
    # print(f"保存后任务数：{len(todos)}")
    # print(f"任务内容：{todos}")
