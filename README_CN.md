# FusionBrew Apps Tap

[English](README.md)

校验桌面应用和服务清单，构建确定性索引，不包含应用二进制。

## 本地验证

依赖：Git、Make、Python 3.11+ with venv and pip。

```sh
make setup
make check
```

`make lint` 检查格式，`make test` 执行测试，`make build` 构建，`make clean` 清理输出。

主分支和拉取请求执行检查。`v*` 标签通过验证后归档制品，不自动发布到生产环境。

许可：[点击查看](LICENSE)。

## 工程规范

[成员与 Agent 统一规范](AGENTS.md) · [提交与评审流程](CONTRIBUTING.md)
