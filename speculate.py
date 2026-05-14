# import os
# import pandas as pd
# from salary_model import SalaryPredictor
#
# class Speculate:
#     """薪资推测类"""
#
#     def __init__(self):
#         """初始化"""
#         self.predictor = SalaryPredictor()
#         model_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'model')
#         self.model_loaded = self.predictor.load_model(model_path)
#
#         # 如果模型未加载成功，显示警告信息
#         if not self.model_loaded:
#             print("警告：薪资预测模型加载失败，请先运行salary_model.py训练模型")
#
#     def normalize_location(self, city, area=None):
#         """规范化城市和地区信息"""
#         # 处理常见的城市名称格式
#         if '市' not in city and city not in ['北京', '上海', '天津', '重庆']:
#             city = city + '市'
#
#         # 如果area为空，尝试分离city中可能包含的区信息
#         if not area and '区' in city:
#             parts = city.split('区')
#             if len(parts) > 1:
#                 city = parts[0] + '区'
#                 area = parts[1]
#
#         return city, area
#
#     def _prepare_input_data(self, city, area, lan, scale, name, education, experience, skill):
#         """准备模型输入数据"""
#         # 规范化位置信息
#         city, area = self.normalize_location(city, area)
#
#         # 处理职位名称 - 确保职位包含相关技术栈
#         if lan.lower() not in name.lower():
#             name = f"{lan}{name}" if name else lan
#
#         # 处理技能信息
#         skill_text = ' '.join(skill) if isinstance(skill, list) else skill
#
#         # 创建输入数据字典
#         input_data = {
#             'city': city,
#             'area': area,
#             'scale': scale,
#             'name': name,
#             'education': education,
#             'experience': experience,
#             'skill': skill_text
#         }
#
#         return input_data
#
#     def salarySpeculate(self, city, area, lan, scale, name, education, experience, skill):
#         """薪资推测主函数"""
#         # 如果模型未加载，返回0
#         if not self.model_loaded:
#             return 0
#
#         try:
#             # 准备输入数据
#             input_data = self._prepare_input_data(
#                 city, area, lan, scale, name, education, experience, skill
#             )
#
#             # 使用模型进行预测
#             prediction = self.predictor.predict_salary(input_data)
#
#             # 返回预测的平均薪资
#             return int(prediction['avg_salary'])
#
#         except Exception as e:
#             print(f"薪资预测发生错误: {str(e)}")
#             return 0
#
#     def salary_predict_detail(self, city, area, lan, scale, name, education, experience, skill):
#         """获取详细的薪资预测信息"""
#         # 如果模型未加载，返回默认值
#         if not self.model_loaded:
#             return {
#                 'min_salary': 0,
#                 'max_salary': 0,
#                 'avg_salary': 0,
#                 'confidence': 0,
#                 'error': '模型未加载'
#             }
#
#         try:
#             # 准备输入数据
#             input_data = self._prepare_input_data(
#                 city, area, lan, scale, name, education, experience, skill
#             )
#
#             # 使用模型进行预测
#             prediction = self.predictor.predict_salary(input_data)
#
#             return prediction
#
#             except Exception as e:
#             print(f"薪资预测发生错误: {str(e)}")
#             return {
#                 'min_salary': 0,
#                 'max_salary': 0,
#                 'avg_salary': 0,
#                 'confidence': 0,
#                 'error': str(e)
#             }
#
# # 测试代码
# if __name__ == "__main__":
#     sp = Speculate()
#
#     # 测试预测
#     test_data = {
#         'city': '北京',
#         'area': '朝阳区',
#         'lan': 'Python',
#         'scale': '1000-9999人',
#         'name': '开发工程师',
#         'education': '本科',
#         'experience': '3-5年',
#         'skill': ['Python', 'Django', 'Flask', '数据分析', '爬虫']
#     }
#
#     # 基本预测
#     result = sp.salarySpeculate(**test_data)
#     print(f"预测薪资: {result} 元/月")
#
#     # 详细预测
#     detail = sp.salary_predict_detail(**test_data)
#     print(f"薪资区间: {detail['min_salary']} ~ {detail['max_salary']} 元/月")
#     print(f"平均薪资: {detail['avg_salary']} 元/月")
#     print(f"置信度: {detail['confidence']}")
