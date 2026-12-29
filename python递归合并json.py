from copy import deepcopy
def merge_json(a,b):
    #1.如果两个都是字典，递归合并
    if isinstance(a,dict) and isinstance(b,dict):
        res = {}

        #遍历第一个字典
        for key in a:
            if key in b:
                res[key] = merge_json(a[key],b[key])
            else:
                res[key] = deepcopy(a[key])

        #补充第二个字典独有的key
        for key in b:
            if key not in a:
                res[key] = deepcopy(b[key])

        return res

    #2两个都是列表：拼接
    if isinstance(a,list) and isinstance(b,list):
        return deepcopy(a) + deepcopy(b)

    #3.两个都是布尔值：逻辑或
    if type(a) is bool and type(b) is bool:
        return a or b

    #4.两个都是数字：相加
    if type(a) in (int,float) and type(b) in (int,float):
        return a+b

    #5.两个都是字符串
    if isinstance(a,str) and isinstance(b,str):
        return a+b

    #6.其他情况：第二个覆盖第一个
    return deepcopy(b)


json1 = {
    "a": 1,
    "b": [1, 2],
    "c": {"x": 10, "y": "hello"}
}

json2 = {
    "a": 2,
    "b": [3, 4],
    "c": {"x": 20, "y": "world"}
}

print(merge_json(json1, json2))
