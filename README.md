电商零售数据清洗项目

项目简介
这是一个使用 Python 和 pandas 完成的电商零售数据清洗项目。项目基于 Kaggle 的 Online Retail II 数据集，完成了题目要求的基础数据清洗任务。

我完成的内容
读取原始数据：使用 pandas 读取 `data/online_retail_II.csv` 原始数据文件。
删除重复记录：使用 `drop_duplicates()` 方法删除了所有完全相同的记录。
删除 Customer ID 为空的记录：通过智能列名查找，找到客户ID列并删除该列为空的记录。
删除 Quantity <= 0 的记录：删除了数量小于等于0的无效记录。
删除 Price <= 0 的记录：删除了单价小于等于0的无效记录。
处理 InvoiceDate：将发票日期列转换为正确的日期时间格式。
导出清洗结果：将清洗后的数据保存到 `output/cleaned_retail.csv`。
输出统计信息：生成并保存了详细的清洗统计报告到 `output/summary.txt`。

 我的实现思路
1. 数据读取
使用 `pandas.read_csv()` 函数，指定编码格式为 'ISO-8859-1' 来正确读取原始数据文件。在读取后，程序会自动检查并显示数据的所有实际列名，确保后续步骤能正确匹配。

2. 数据清洗
按照题目要求的顺序执行清洗步骤：
删除重复记录：使用 `drop_duplicates()` 方法。
删除空客户ID：通过智能列名查找功能，自动匹配不同命名格式的客户ID列（如 CustomerID、Customer ID 等），然后使用 `dropna()` 删除该列为空的行。
删除无效数量和单价：通过智能列名查找找到数量列和单价列，使用条件筛选（`df[列] > 0`）删除无效值。
日期格式转换：使用 `pd.to_datetime()` 将日期列转换为标准的日期时间格式。

在每一步清洗前后记录数据行数，从而计算出被删除的行数。

3. 导出结果
使用 `to_csv()` 方法将清洗后的 DataFrame 导出为 CSV 文件，并设置 `index=False` 避免保存不必要的索引列。

4. 统计信息
将每一步清洗的删除行数、原始行数和清洗后行数整理成详细报告，同时打印在终端并写入 `summary.txt` 文件。

运行方式
1. 创建虚拟环境：
bash

python -m venv .venv


2. 激活虚拟环境：
Windows (PowerShell):

bash

.venv\Scripts\Activate.ps1


Windows (命令提示符):

bash

.venv\Scripts\activate


Mac/Linux:

bash

source .venv/bin/activate


3. 安装依赖：

bash

pip install -r requirements.txt


4. 准备数据：将数据集文件 `online_retail_II.csv` 放置在项目根目录下的 `data/` 文件夹内。

5. 运行程序：

bash

python main.py


6. 查看结果：运行成功后，清洗结果将自动生成在 `output/` 目录下，包含：
`cleaned_retail.csv`：清洗后的干净数据
`summary.txt`：详细的清洗统计报告

文件结构

dev-2026-03/

├── data/                   # 原始数据目录

│   └── online_retail_II.csv

├── output/                 # 输出结果目录（运行后自动生成）

│   ├── cleaned_retail.csv

│   └── summary.txt

├── .venv/                  # Python 虚拟环境

├── scripts/                # 辅助脚本目录

├── main.py                 # 主程序

├── README.md               # 项目说明

├── requirements.txt        # 项目依赖

└── 其他配置文件...

注意事项
1. 如果虚拟环境激活失败，请检查终端类型，Windows 用户建议使用命令提示符（CMD）终端。
2. 程序会自动智能匹配列名，即使原始数据的列名格式有差异（如大小写、空格等）也能正确处理。
3. 程序会打印详细的运行日志，方便排查问题。