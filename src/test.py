# import os
# import json 
# import math

# class TodoStorage:
#     def __init__(self,filepath="data/todos.json"):
#         self.filepath = filepath
    
#     def load_todos(self):
#         #这里只是验证filepath文件是否存在，如果不存在则返回【】,如果存在
#         if not os.path.exists(self.filepath):
#             print(self.filepath)
#             print(f"程序异常")
#             print(f"exists方法返回什么：{os.path.exists(self.filepath)}")
#             return []
#         #写法一
#         # if os.path.exists(self.filepath):
#         #     pass
#         # else : #文件不存在
#         #     return []
#         #写法二
#         # if os.path.exists[self.filepath] == False:
#         #     return []
       


#         try:
#             with open(self.filepath,'r',encoding='utf-8') as f:
#                 data = json.load(f)
#                 return data
#         except json.JSONDecodeError:
#             return []

# if __name__ == "__main__":
#     storage = TodoStorage()
#     todos = storage.load_todos()
#     print(f"打印：{todos}")
#     print(f"长度：{len(todos)}")
#     print(todos)

        




# import json
# import os

# class TodoStorage:
#     def __init__(self,filepath="data/todos.json"):
#         self.filepath = filepath
#         print(self.filepath)
    
#     def load_todos(self):
#         """从json文件加载所有待办事项"""
#         #检查文件是否存在
#         if not os.path.exists(self.filepath):
#             return [] 
#         try:
#             #打开文件并读取json
#             with open(self.filepath,'r',encoding='utf-8') as f:
#                 data = json.load(f)
#                 print(f"{f}")
#                 print(data)
#                 return data
#         except json.JSONDecodeError:
#             #如果文件内容不是有效的json，返回空列表
#             return []
        
# if __name__ == "__main__":
#     print(f"程序开始")
#     storage = TodoStorage()
#     todos = storage.load_todos()
#     print(todos)
#     print(f"加载的任务数量：{len(todos)}")
#     print(f"任务内容：{todos}")

import os
import json

class TodoStorage:
    def __init__(self,filepath="data/todos.json"):
        self.filepath = filepath

    #从文件加载所有待办事项
    def load_todos(self):
        if not os.path.exists(self.filepath):
            return []
        try:
            with open(self.filepath,'r',encoding='utf-8') as f:
                data = json.load(f)
                return data
        except json.JSONDecodeError:
            return []
    
    #保存待办到json文件中：
    def save_todos(self,todos):
        #看目录是否存在这个json文件，如果没有就创建
        try:
            os.makedirs(os.path.dirname(self.filepath),exist_ok=True)
            with open(self.filepath,'w',encoding='utf-8') as f:
                json.dump(todos,f,ensure_ascii=False,indent=2)
                return True
        except Exception as e:
            return e
        




if __name__ == "__main__":
    storage = TodoStorage()
    todos = storage.load_todos()
    print(f"todos：{todos}")
    result = storage.save_todos([{
        "id":"1",
        "task":"购物"
    },
    {
        "id":"2",
        "task":"开会"
    },
    {
        "id":"3",
        "task":"学习"
    }
    ])
    print(f"添加任务后的todos：{result}")