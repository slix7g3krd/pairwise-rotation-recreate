# pairwise-rotation-recreate

## 领域

应用开发

## 主题

屏幕旋转与页面重建

## 说明

草稿按状态持久化、播放按位置恢复、请求按生命周期取消。

## 目录

- `mobile/__init__.py`
- `mobile/rotation.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_rotation.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
