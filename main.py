# 请在这里完成你的数据清洗程序。
# 你需要：
# 1. 读取 data/ 目录中的原始数据文件
# 2. 删除重复记录
# 3. 删除 Customer ID 为空的记录
# 4. 删除 Quantity <= 0 的记录
# 5. 删除 Price <= 0 的记录
# 6. 把 InvoiceDate 转成日期时间格式
# 7. 导出清洗后的结果到 output/ 目录
# 8. 输出基础清洗统计信息
import pandas as pd
import os

def find_column(df, possible_names):
    """智能查找列名：不区分大小写，支持部分匹配"""
    for name in possible_names:
        # 精确匹配
        if name in df.columns:
            return name
        # 不区分大小写的匹配
        for col in df.columns:
            if col.lower() == name.lower():
                return col
        # 部分包含匹配
        for col in df.columns:
            if name.lower() in col.lower():
                return col
    return None

def main():
    """
    主函数：执行数据清洗全流程。
    """
    # 1. 定义文件路径
    input_file = 'data/online_retail_II.csv'
    output_file = 'output/cleaned_retail.csv'
    summary_file = 'output/summary.txt'

    # 确保输出目录存在
    os.makedirs('output', exist_ok=True)

    # 2. 读取原始数据
    print("正在读取数据...")
    try:
        # 指定正确的编码，并处理可能的解析错误
        df = pd.read_csv(input_file, encoding='ISO-8859-1')
        
        # 调试：查看列名
        print("="*60)
        print("【重要】您的数据实际列名列表：")
        for i, col in enumerate(df.columns, 1):
            print(f"  第{i}列: '{col}'")
        print("="*60)
        
    except FileNotFoundError:
        print(f"错误：未找到数据文件，请确保 '{input_file}' 存在。")
        return
    except Exception as e:
        print(f"读取文件时发生错误: {e}")
        return

    original_rows = len(df)
    print(f"原始数据总行数: {original_rows:,}")
    
    # 初始化统计字典
    stats = {'original_rows': original_rows}

    # 3. 智能查找关键列
    print("\n正在智能匹配列名...")
    
    # 查找客户ID列
    customer_col = find_column(df, ['CustomerID', 'Customer ID', 'customerid', 'customer'])
    if customer_col:
        print(f"✓ 找到客户ID列: '{customer_col}'")
    else:
        print("✗ 警告：未找到客户ID相关列，但将继续处理其他清洗")
        customer_col = None
    
    # 查找单价列
    price_col = find_column(df, ['UnitPrice', 'Unit Price', 'unitprice', 'price', '单价'])
    if price_col:
        print(f"✓ 找到单价列: '{price_col}'")
    else:
        print("✗ 错误：未找到单价列，这是必需列")
        # 打印所有列供参考
        print("可用列:", list(df.columns))
        return
    
    # 查找数量列
    quantity_col = find_column(df, ['Quantity', 'quantity', 'Qty', '数量'])
    if quantity_col:
        print(f"✓ 找到数量列: '{quantity_col}'")
    else:
        print("✗ 错误：未找到数量列，这是必需列")
        return
    
    # 查找日期列
    date_col = find_column(df, ['InvoiceDate', 'Invoice Date', 'invoicedate', 'Date', '日期'])
    if date_col:
        print(f"✓ 找到日期列: '{date_col}'")
    else:
        print("✗ 错误：未找到日期列，这是必需列")
        return
    
    print("列名匹配完成，开始数据清洗...")
    
    # 4. 数据清洗
    # 4.1 删除完全重复的记录
    df_before = len(df)
    df.drop_duplicates(inplace=True)
    stats['duplicates_removed'] = df_before - len(df)
    print(f"  删除重复记录: {stats['duplicates_removed']:,} 行")

    # 4.2 删除 CustomerID 为空的记录（如果有此列）
    if customer_col:
        df_before = len(df)
        df.dropna(subset=[customer_col], inplace=True)
        stats['null_customerid_removed'] = df_before - len(df)
        print(f"  删除客户ID为空记录: {stats['null_customerid_removed']:,} 行")
    else:
        stats['null_customerid_removed'] = 0

    # 4.3 删除 Quantity <= 0 的记录
    df_before = len(df)
    df = df[df[quantity_col] > 0]
    stats['invalid_quantity_removed'] = df_before - len(df)
    print(f"  删除数量<=0记录: {stats['invalid_quantity_removed']:,} 行")

    # 4.4 删除 UnitPrice <= 0 的记录
    df_before = len(df)
    df = df[df[price_col] > 0]
    stats['invalid_price_removed'] = df_before - len(df)
    print(f"  删除单价<=0记录: {stats['invalid_price_removed']:,} 行")

    # 4.5 将 InvoiceDate 转为正确的日期时间格式
    df[date_col] = pd.to_datetime(df[date_col])
    print(f"  已转换日期格式")

    # 最终清洗后的行数
    cleaned_rows = len(df)
    stats['cleaned_rows'] = cleaned_rows
    stats['total_removed'] = original_rows - cleaned_rows

    # 5. 导出清洗后的结果
    print("\n正在导出清洗后的数据...")
    df.to_csv(output_file, index=False)
    print(f"✓ 清洗后的数据已保存至: {output_file}")

    # 6. 输出并保存基础清洗统计信息
    summary_content = f"""数据清洗完成！
{'='*60}
原始数据总行数: {stats['original_rows']:,}
清洗后数据总行数: {stats['cleaned_rows']:,}
总删除行数: {stats['total_removed']:,}
{'-'*60}
详细删除项：
  - 删除的重复记录: {stats['duplicates_removed']:,}
  - 删除的客户ID为空记录: {stats['null_customerid_removed']:,}
  - 删除的数量<=0记录: {stats['invalid_quantity_removed']:,}
  - 删除的单价<=0记录: {stats['invalid_price_removed']:,}
{'='*60}
"""
    print(summary_content)

    with open(summary_file, 'w', encoding='utf-8') as f:
        f.write(summary_content)
    print(f"✓ 统计信息已保存至: {summary_file}")
    print(f"\n✅ 任务完成！请在项目文件夹中查看 'output/' 目录下的结果文件。")

if __name__ == '__main__':
    main()