from .storage import TodoStorage
import sys
from datetime import datetime


class TodoManager:
    def __init__(self):
        self.storage = TodoStorage()
    
    def add_todo(self,task_text):
        try:
            """添加新待办事项"""
            todos = self.storage.load_todos()
            print(f"当前有{len(todos)}个任务")

            max_id = 0 #初始化
            #2.生成新ID
            if len(todos)==0:
                new_id = 1 #第一个任务
            else:
                #找出最大的ID
            
                for todo in todos:
                    current_id = todo.get("id",0)
                    if current_id > max_id:
                        max_id = current_id
                new_id = max_id +1 
            # print(f"新任务ID：{new_id}")
            # print(f"任务内容:{task_text}")
            #3.创建完整的任务对象
            new_todo = {
                "id":new_id,
                "task":task_text,
                "status":"pending",
                "created_at":datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            print(f"新任务ID：{new_id}")
            print(f"任务内容：{task_text}")
            print(f"任务对象：{new_todo}")
            #4.添加到列表
            todos.append(new_todo)
            # todos.append(new_todo) 
            print(f"todos数组里面：{todos}")
            #5.保存到json文件里面 
            success = self.storage.save_todos(todos)
            if success:
                print(f"任务'{task_text}'已保存，ID：{new_id}")
                return new_id
            else:
                print(f"保存失败")
                return None
        except Exception as e:
            print(f"添加任务时出错：{e}")
            return None
    
    def list_todos(self):
        """业务层只返回数据"""
        # print(f"list方法里面的self：{vars(self)}")
        # return self.storage.load_todos()
        todos = self.storage.load_todos()
    
        print("序号\tID\t任务\t状态")
        print("-" * 40)
    
        for index, todo in enumerate(todos):
            print(f"{index+1}\t{todo['id']}\t{todo['task']}\t{todo['status']}")
    
    def delete_todo(self,todo_id):
        """删除指定ID任务"""
        #1.加载数据
        todos = self.storage.load_todos()
        #2.查找要删除的任务（业务逻辑）
        for i,todo in enumerate(todos):
            if todo.get("id") == todo_id:
                #3.删除找到的任务
                deleted_task = todos.pop(i)
                #4.保存更新后的数据（数据层调用）
                success = self.storage.save_todos(todos)

                if success:
                    return(True,f"已删除任务：{deleted_task['task']}")
                else:
                    return (False,"保存失败")
        #5.如果循环结束都还没有找到
        return (False,f"找不到ID为{todo_id}的任务")
    
    def update_todo_status(self,todo_id,new_status=None):
        """更新任务状态"""
        #1.加载数据 
        todos = self.storage.load_todos()
        #2.查找要更新的任务（业务逻辑）
        for i,todo in enumerate(todos):
            # if todo.get("id") == todo_id:
            #     #3.更新任务状态
            #     todo["task"] = new_task
            #     todo["status"] = new_status
            #     #4.保存更新后的数据（数据层调用）
            #     success = self.storage.save_todos(todos)
            if todo.get("id") == todo_id:
                old_status = todo.get("status","pending")
                todo["status"] = new_status 
                todo["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                #6.保存更新后的数据（数据层调用）
                success = self.storage.save_todos(todos)
            
                if success:
                    return (True,f"任务状态从{old_status}变更为{new_status}")
                else:
                    return (False,"保存失败")
        #5.如果循环结束都还没有找到
        return (False,f"找不到ID为{todo_id}的任务")
    
    def update_todo(self, todo_id, new_task):
        """更新任务内容"""
        #1.加载数据
        todos = self.storage.load_todos()
        #2.查找要更新的任务
        for todo in todos:
            if todo.get("id") == todo_id:
                old_task = todo.get("task", "")
                todo["task"] = new_task
                todo["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                #3.保存更新后的数据
                success = self.storage.save_todos(todos)
                
                if success:
                    return (True, f"任务内容已更新：'{old_task}' -> '{new_task}'")
                else:
                    return (False, "保存失败")
        #4.如果循环结束都还没有找到
        return (False, f"找不到ID为{todo_id}的任务")
    


    
    
        
        

if __name__ == "__main__":
    manager = TodoManager()
    storage = TodoStorage()
    storage.save_todos([])
    print(storage.save_todos([]))
    # print(sys.path)
    #测试1：第一次添加（应该ID=1）
    print("\n测试1：第一个任务")
    task_id = manager.add_todo("买牛奶")
    print(f"返回的ID：{task_id}")

    # #测试2：手动添加一个任务到文件，然后测试第二个任务
    # print("\n测试2：手动添加后测试")
    # #先手动保存一个任务
    # # from storage import TodoStorage
    # storage = TodoStorage()
    # storage.save_todos([
    #     {
    #         "id":5,
    #         "task":"已有任务",
    #         "status":"pending"
    #     }
    # ])
    # #添加新任务
    # task_id = manager.add_todo("写报告")
    # print(f"返回的ID：{task_id}") 
    # my_dict = {"id":1,"name":"test"}
    # print(my_dict.get("id",0))
    
    #添加第二个任务
    print(f"测试2:第二个任务")
    task_id = manager.add_todo("写报告")
    print(f"第二个任务ID：{task_id}")

    #添加第三个任务
    print(f"测试3：第三个任务")
    task_id = manager.add_todo("开会")
    #再次验证
    # todos = storage.load_todos()
    # print(f"任务详情：{todos}")
    todos = manager.list_todos()
    print(f"列表：{todos}")

    #查看实例的所有属性
    print("\n使用vars(manager)查看实例属性：")
    print(vars(manager))
    #查看实例属性方法二
    print("\n2.使用manager.__dict__查看实例属性：")
    print(manager.__dict__)
    #查看所有属性和方法
    print("\n.使用dir(manager)查看说一说属性和方法：")
    for item in dir(manager):
        if not item.startswith('_'):
            print(f"-{item}")
    #查看storage实例的属性
    print("n\4.查看storage实例的属性：")
    print(f"storage类型：{type(manager.storage)}")
    print(f"storage属性：{vars(manager.storage)}")
    print(f"storage方法：{[
        m for m in dir(manager.storage) if not m.startswith('_')
    ]}")

    #可视化展示：
    print("\n📊 对象关系图：")
    print("manager (TodoManager实例)")
    print("  │")
    print("  ├── 地址: " + hex(id(manager)))
    print("  │")
    print("  └── self.storage (TodoStorage实例)")
    print("        │")
    print("        ├── 地址: " + hex(id(manager.storage)))
    print("        │")
    print("        └── 属性: ")
    for key, value in vars(manager.storage).items():
        print(f"{key}: {value}")
    
    #delete_todo功能测试区：
    print("\n测试删除功能")
    print("-" * 40)

    #线查看当前所有任务
    print("删除当前任务列表：")
    for todo in manager.list_todos():
        print(f"ID:{todo['id']} - {todo['task']}")
    
    #测试删除存在的任务
    print("\n 测试删除ID=2：")
    success,msg = manager.delete_todo(2)
    print(f"结果：{msg}")

    #测试删除不存在的任务
    print("\n测试删除ID = 999：")
    success,msg = manager.delete_todo(999)
    print(f"结果：{msg}")

    #查看删除后的列表
    print("\n删除后任务列表：")
    for todo in manager.list_todos():
        print(f"ID:{todo['id']} - {todo['task']}")

    manager.update_todo_status(1,"健身","done")
    print("\n更新后任务列表：")
    for todo in manager.list_todos():
        print(f"ID:{todo['id']} - {todo['task']} - {todo['status']}")

   
   
   