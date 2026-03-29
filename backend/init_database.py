from app import create_app, db
from app.models.ai_term import AITerm, AICourse
from app.models.user import User
import json

app = create_app()

# AI术语数据
ai_terms_data = [
    {
        'term': '人工智能 (AI)',
        'category': '基础概念',
        'definition': '人工智能是计算机科学的一个分支，致力于创建能够执行通常需要人类智能的任务的系统。',
        'detailed_explanation': '人工智能（Artificial Intelligence，简称AI）是指由人工制造的机器或计算机系统所表现出的智能行为。它包括学习、推理、识别、理解自然语言、感知和解决问题等能力。AI可以分为弱人工智能（专注于特定任务）和强人工智能（具有人类水平的通用智能）。',
        'examples': json.dumps([
            '语音助手如Siri、Alexa',
            '图像识别系统',
            '自动驾驶汽车',
            '推荐算法'
        ]),
        'related_terms': json.dumps(['机器学习', '深度学习', '神经网络']),
        'difficulty_level': 1,
        'tags': json.dumps(['基础', '概念', '智能'])
    },
    {
        'term': '机器学习 (ML)',
        'category': '机器学习',
        'definition': '机器学习是AI的一个子领域，它使计算机系统能够自动学习和改进经验，而无需明确编程。',
        'detailed_explanation': '机器学习算法通过分析大量数据来识别模式，并使用这些模式对新数据进行预测或决策。它主要包括监督学习、无监督学习和强化学习三种类型。机器学习的核心思想是让计算机从数据中自动学习规律，而不是依靠人工编写具体的规则。',
        'examples': json.dumps([
            '垃圾邮件过滤',
            '房价预测',
            '客户分群',
            '异常检测'
        ]),
        'related_terms': json.dumps(['监督学习', '无监督学习', '深度学习']),
        'difficulty_level': 2,
        'tags': json.dumps(['算法', '数据', '预测'])
    },
    {
        'term': '深度学习 (DL)',
        'category': '深度学习',
        'definition': '深度学习是机器学习的一个分支，它使用多层神经网络来模拟和学习数据中的复杂模式。',
        'detailed_explanation': '深度学习受到人脑神经元连接方式的启发，使用人工神经网络（特别是深度神经网络）来处理信息。与传统机器学习相比，深度学习能够自动提取特征，处理更复杂的数据类型如图像、音频和文本。深度学习在计算机视觉、自然语言处理和语音识别等领域取得了突破性进展。',
        'examples': json.dumps([
            '图像分类和识别',
            '语音转文字',
            '机器翻译',
            'AlphaGo围棋程序'
        ]),
        'related_terms': json.dumps(['神经网络', '卷积神经网络', '循环神经网络']),
        'difficulty_level': 3,
        'tags': json.dumps(['神经网络', '特征学习', '复杂模式'])
    },
    {
        'term': '大语言模型 (LLM)',
        'category': '大模型',
        'definition': '大语言模型是基于海量文本数据训练的深度神经网络，能够理解和生成人类语言。',
        'detailed_explanation': '大语言模型（Large Language Model）通常拥有数十亿到数万亿参数，通过在大量文本数据上进行预训练来学习语言的统计规律。它们能够执行各种自然语言处理任务，如文本生成、问答、翻译、摘要等。代表性模型包括GPT系列、BERT、LLaMA等。LLM的出现标志着AI在自然语言理解方面的重要突破。',
        'examples': json.dumps([
            'GPT-4',
            'Claude',
            '文心一言',
            '通义千问'
        ]),
        'related_terms': json.dumps(['Transformer', '预训练', '微调']),
        'difficulty_level': 4,
        'tags': json.dumps(['语言模型', '预训练', '生成式AI'])
    },
    {
        'term': '神经网络',
        'category': '深度学习',
        'definition': '神经网络是一种模仿生物神经网络结构和功能的计算模型，由相互连接的节点（神经元）组成。',
        'detailed_explanation': '人工神经网络（Artificial Neural Network）由输入层、隐藏层和输出层组成，每层包含多个神经元。神经元通过权重连接，并使用激活函数来决定是否激活。通过调整权重，神经网络可以学习从输入到输出的映射关系。深度学习中的深度指的是网络具有多个隐藏层。',
        'examples': json.dumps([
            '感知机',
            '多层感知机',
            '卷积神经网络',
            '循环神经网络'
        ]),
        'related_terms': json.dumps(['神经元', '权重', '激活函数']),
        'difficulty_level': 3,
        'tags': json.dumps(['网络结构', '神经元', '连接'])
    },
    {
        'term': 'Transformer',
        'category': '深度学习',
        'definition': 'Transformer是一种基于注意力机制的神经网络架构，彻底改变了自然语言处理领域。',
        'detailed_explanation': 'Transformer架构于2017年由Google提出，完全基于注意力机制，摒弃了传统的循环和卷积结构。它能够并行处理序列数据，大大提高了训练效率。Transformer的自注意力机制允许模型在处理每个词时考虑句子中所有其他词的关系，从而更好地理解上下文。这一架构成为了现代大语言模型的基础。',
        'examples': json.dumps([
            'BERT',
            'GPT系列',
            'T5',
            'BART'
        ]),
        'related_terms': json.dumps(['注意力机制', '编码器', '解码器']),
        'difficulty_level': 4,
        'tags': json.dumps(['架构', '注意力', '并行处理'])
    }
]

def init_database():
    with app.app_context():
        # 创建所有表
        db.create_all()
        print("数据库表创建成功！")

        # 检查是否已有数据
        if AITerm.query.count() == 0:
            # 添加AI术语数据
            for term_data in ai_terms_data:
                term = AITerm(**term_data)
                db.session.add(term)

            db.session.commit()
            print(f"成功添加 {len(ai_terms_data)} 个AI术语！")
        else:
            print("AI术语数据已存在，跳过初始化。")

        # 添加示例课程
        if AICourse.query.count() == 0:
            courses_data = [
                {
                    'title': 'AI基础入门',
                    'description': '从零开始学习人工智能的基本概念和原理',
                    'category': '基础概念',
                    'difficulty_level': 1,
                    'duration': 120,
                    'content': '本课程将介绍人工智能的基本概念、发展历史、主要应用领域等基础知识。',
                    'prerequisites': '无特殊要求，适合初学者',
                    'learning_objectives': '理解AI的基本概念，了解AI的应用场景',
                    'tags': json.dumps(['入门', '基础', '概念']),
                    'is_published': True
                },
                {
                    'title': '机器学习实战',
                    'description': '通过实际案例学习机器学习算法和应用',
                    'category': '机器学习',
                    'difficulty_level': 2,
                    'duration': 180,
                    'content': '本课程将介绍监督学习、无监督学习等核心算法，并通过Python实战练习。',
                    'prerequisites': 'Python基础，数学基础',
                    'learning_objectives': '掌握常用机器学习算法，能够进行实际项目开发',
                    'tags': json.dumps(['实战', '算法', 'Python']),
                    'is_published': True
                },
                {
                    'title': '深度学习原理',
                    'description': '深入理解神经网络和深度学习的核心原理',
                    'category': '深度学习',
                    'difficulty_level': 3,
                    'duration': 240,
                    'content': '本课程将深入讲解神经网络结构、反向传播算法、CNN、RNN等深度学习核心内容。',
                    'prerequisites': '机器学习基础，线性代数，微积分',
                    'learning_objectives': '理解深度学习原理，能够设计和训练神经网络',
                    'tags': json.dumps(['神经网络', '深度学习', '原理']),
                    'is_published': True
                }
            ]

            for course_data in courses_data:
                course = AICourse(**course_data)
                db.session.add(course)

            db.session.commit()
            print(f"成功添加 {len(courses_data)} 个示例课程！")

        # 添加管理员用户（用于测试）
        if User.query.filter_by(username='admin').first() is None:
            admin = User(
                username='admin',
                email='admin@example.com',
                full_name='管理员',
                role='admin'
            )
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
            print("管理员用户创建成功！")

if __name__ == '__main__':
    init_database()