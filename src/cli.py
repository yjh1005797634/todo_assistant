
"""
Docstring for src.cl
基本命令格式 python main.py <command> [options]
具体命令示例
python main.py add "买牛奶"
python main.py list
python main.py update 1 "新任务" "done"
python main.py delete 3
"""
import click
from .todo_manager import TodoManager
from datetime import datetime

#创建TodoManager实例
manager = TodoManager()

@click.group()
def cli():
    """命令行工具"""
    pass

@cli.command()
@click.argument("task_text")
def add(task_text):
    """添加新任务"""
    #1.添加任务
    task_id = manager.add_todo(task_text)
    if task_id:
        click.echo(f"添加成功，任务ID：{task_id}")
    else:
        click.echo("添加失败")

@cli.command()
@click.option('--status',default='all',help='过滤状态:all,pending,completed')
def list(status):
    todos = manager.list_todos()
    if not todos:
        click.echo("暂无任务")
        return
    click.echo("\n 任务列表：")
    click.echo("-"*50)

    for todo in todos:
        if status != 'all' and todo.get('status') != status:
            continue
            
        status_icon = "✅" if todo.get('status') == 'completed' else "⏳"
        click.echo(f"{status_icon} ID:{todo['id']} - {todo['task']}")
        click.echo(f"   状态: {todo.get('status', 'pending')}")
        click.echo(f"   创建时间: {todo.get('created_at', '未知')}")
        click.echo()

@cli.command()
@click.argument('task_id', type=int)
@click.argument('new_text')
def update(task_id, new_text):
    """修改任务内容
    
    示例: python main.py update 1 "学习AI编程"
    """
    success, message = manager.update_todo(task_id, new_text)
    if success:
        click.echo(f"✅ {message}")
    else:
        click.echo(f"❌ {message}")

@cli.command()
@click.argument('task_id', type=int)
def complete(task_id):
    """标记任务为已完成
    
    示例: python main.py complete 1
    """
    success, message = manager.update_todo_status(task_id, "completed")
    if success:
        click.echo(f"✅ {message}")
    else:
        click.echo(f"❌ {message}")

@cli.command()
@click.argument('task_id', type=int)
def delete(task_id):
    """删除任务
    
    示例: python main.py delete 1
    """
    success, message = manager.delete_todo(task_id)
    if success:
        click.echo(f"✅ {message}")
    else:
        click.echo(f"❌ {message}")

if __name__ == "__main__":
    cli()
