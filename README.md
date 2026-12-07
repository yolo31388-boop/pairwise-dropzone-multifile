# pairwise-dropzone-multifile

## 领域

应用开发

## 主题

拖拽上传与多文件

## 说明

批量按队列、目录按展开、删除按中止。

## 目录

- `web/__init__.py`
- `web/dropzone.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_dropzone.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
