"""
测试模块
"""
import unittest
import os
import tempfile
from src.todo_manager import TodoManager
from src.storage import TodoStorage

class TestTodoManager(unittest.TestCase):
    def setUp(self):
        # 创建临时文件用于测试
        self.temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.json')
        self.storage = TodoStorage(filepath=self.temp_file.name)
        self.manager = TodoManager()
    
    def test_add_todo(self):
        """测试添加任务"""
        task_id = self.manager.add_todo("测试任务")
        self.assertIsNotNone(task_id)
    
    def test_delete_todo(self):
        """测试删除任务"""
        # TODO: 实现删除测试
        pass

if __name__ == '__main__':
    unittest.main()
