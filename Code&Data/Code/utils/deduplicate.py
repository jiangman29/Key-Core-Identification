# 去除重复项：第一个函数适用于列表中包含字典的情况，通过字典中指定键的值来判断是否重复。第二个函数用于简单的字符串列表去重。

def deduplicate_by_field(content, key):
    # 使用集合(set)来去重
    unique_data = []
    seen_inputs = set()

    for item in content:
        input_text = item[key].strip()
        if input_text not in seen_inputs:
            unique_data.append(item)
            seen_inputs.add(input_text)
    return unique_data

def deduplicate_list(content,):
    # 使用集合(set)来去重
    unique_data = []
    seen_inputs = set()

    for item in content:
        input_text = item.strip()
        if input_text not in seen_inputs:
            unique_data.append(item)
            seen_inputs.add(input_text)
    return unique_data

