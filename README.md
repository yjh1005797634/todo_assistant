
## 🚀 快速开始

### 环境要求
- Python 3.8+
- pip包管理器

### 安装步骤

1. **克隆项目**
```bash
git clone <你的仓库地址>
cd todo_assistant
```

2. **创建虚拟环境**
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

3. **安装依赖**
```bash
pip install -r requirements.txt
```

4. **配置环境变量**
```bash
cp .env.example .env
# 编辑.env文件，添加你的DeepSeek API密钥
```

### 基本使用

```bash
# 添加任务
python main.py add "买牛奶"

# 列出所有任务
python main.py list

# 标记任务完成
python main.py complete 1

# 更新任务内容
python main.py update 1 "买酸奶"

# 删除任务
python main.py delete 1
```

## 🔧 开发指南

### 项目架构



用户输入 → CLI解析 → 业务逻辑 → 数据存储 → 结果返回
**三层架构设计：**
1. **界面层 (CLI)**：命令行交互和参数解析
2. **业务层 (TodoManager)**：核心业务逻辑处理
3. **数据层 (Storage)**：数据持久化操作

### 扩展开发

项目采用模块化设计，易于扩展新功能：

```python
# 添加新的AI功能示例
def ai_add_task(natural_language_input):
    # 1. AI解析自然语言
    # 2. 提取任务信息
    # 3. 调用现有业务逻辑
    pass
```

## 🤝 贡献指南

欢迎提交Issue和Pull Request！在贡献代码前请：

1. Fork本项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启Pull Request

## 📄 许可证

本项目采用MIT许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🙏 致谢

- [Click](https://click.palletsprojects.com/) - 优秀的命令行界面框架
- [DeepSeek](https://www.deepseek.com/) - 提供强大的AI能力支持

---

**开始使用智能待办助手，让任务管理变得更智能！** 🎯

智能待办助手：一个基于命令行的智能待办事项管理工具，支持自然语言输入和ai自动分类

项目目标：掌握python项目结构、ai集成、数据持久化、命令行界面开发等技能

功能需求：
一、基础功能v1.0
1.任务增删改查：
    ①添加任务：通过命令行参数添加任务，例如：todo add “买牛奶”
    ②列出任务：显示所有任务，包括任务ID、内容、状态、创建时间；
    ③删除任务：通过任务ID删除任务；
    ④标记完成：通过任务ID标记任务为已完成
    ⑤修改任务：通过ID修改任务内容
2.数据持久化：
    使用json文件存储任务数据
    程序启动时加载数据，退出时保存数据
3.命令行界面：
    使用click库构建命令行界面
    提供清晰的帮助信息

二、ai集成功能v2.0
1.自然语言添加任务：
    支持自然语言输入，例如：tode“明天下午3点开会”，程序自动解析任务内容和时间；
    使用大模型api进行自然语言理解
2.自动分类：
    ai根据任务内容自动分类：如工作、学习、生活、购物等
    可手动调整分类
3.智能提醒：
    解析时间的任务，在指定时间提醒用户（可先实现为在列表时高亮显示临近的任务）
4.任务优先级判断：
    ai根据任务内容和时间自动判断优先级（高、中、低）


三、高级功能v3.0
1.多用户支持
2.web界面：通过浏览器访问
3.数据统计：任务完成率、分类分布等
4.导出功能：支持导出为csv或PDF

四、技术栈：
Python 
click 命令行界面
deepseek api
json 数据存储（sqlite替代json）

五、核心技术架构
用户输入 → cli解析 → ai意图识别 → 工具调用 → 数据存储 → 结果返回

六、三层架构：
1.数据层：storage：json文件操作
2.业务层：todo_manager.py：任务管理逻辑
3.界面层：cli.py：命令行交互
4.ai层：大模型集成
