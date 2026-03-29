#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
AI学习网站后端启动脚本
使用Flask框架开发
"""
import os
import sys
from app import create_app, db
from app.models.user import User
from app.models.ai_term import AITerm, AICourse

# 获取配置名称，默认为development
config_name = os.environ.get('FLASK_ENV', 'development')
app = create_app(config_name)

# 添加shell上下文
@app.shell_context_processor
def make_shell_context():
    """配置Flask shell上下文"""
    return {
        'db': db,
        'User': User,
        'AITerm': AITerm,
        'AICourse': AICourse
    }

# 添加CLI命令
@app.cli.command()
def init_db():
    """初始化数据库"""
    db.create_all()
    print('数据库表创建成功！')

@app.cli.command()
def drop_db():
    """删除所有数据库表（慎用）"""
    if input('确定要删除所有数据吗？输入 yes 确认: ') == 'yes':
        db.drop_all()
        print('数据库表已删除！')

@app.cli.command()
def create_admin():
    """创建管理员用户"""
    username = input('管理员用户名: ')
    email = input('管理员邮箱: ')
    password = input('管理员密码: ')
    
    if User.query.filter_by(username=username).first():
        print('用户名已存在！')
        return
    
    if User.query.filter_by(email=email).first():
        print('邮箱已被注册！')
        return
    
    admin = User(
        username=username,
        email=email,
        role='admin'
    )
    admin.set_password(password)
    db.session.add(admin)
    db.session.commit()
    print(f'管理员 {username} 创建成功！')


if __name__ == '__main__':
    # 开发环境配置
    host = os.environ.get('FLASK_HOST', '0.0.0.0')
    port = int(os.environ.get('FLASK_PORT', 5000))
    debug = config_name == 'development'
    
    print(f'启动AI学习网站后端服务...')
    print(f'环境: {config_name}')
    print(f'地址: http://{host}:{port}')
    print(f'调试模式: {debug}')
    
    app.run(
        host=host,
        port=port,
        debug=debug,
        use_reloader=debug
    )
