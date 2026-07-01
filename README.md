# 接口自动化测试实战项目 (Postman + Newman)

## 📖 项目简介
本项目是一个基于 **Postman** 和 **Newman** 的接口自动化测试实践。它演示了如何通过 Postman 设计带依赖传递（Token 提取）的测试用例，并使用 Newman 命令行工具实现无界面执行，最终生成可视化的测试报告。

## ✨ 核心功能
*   **依赖传递**: 通过环境变量，实现 `登录 -> 获取Token -> 查询用户信息` 的完整业务流自动化。
*   **多维度校验**: 对每个接口都进行了包括状态码、响应时间、返回字段的自动化断言。
*   **报告生成**: 支持通过 Newman 生成 HTML 格式的可视化测试报告。

## 🛠️ 技术栈
*   **Postman**: 用于设计、调试和管理接口测试用例。
*   **Newman**: Postman 官方命令行工具，用于在无界面环境下执行测试。
*   **Node.js / npm**: Newman 的运行环境。

## 🚀 快速开始

### 1. 环境准备
*   确保已安装 [Node.js](https://nodejs.org/) (建议 v14 及以上版本) 和 npm。
*   克隆本项目到本地。

### 2. 安装 Newman
在项目根目录下执行：
```bash
npm install newman --save-dev
```

### 3. 运行测试
在项目根目录下执行以下命令，运行测试并生成 HTML 报告：
```bash
npx newman run collections/MyWorkProject.postman_collection.json \
--env-var "base_url=https://reqres.in" \
--reporters html \
--reporter-html-export reports/work_report.html
```

### 4. 查看报告
执行成功后，在 `reports/` 文件夹下找到 `work_report.html` 文件，用浏览器打开即可查看详细的测试结果。

## 📊 测试报告示例
(此处可以放一张你生成的 `work_report.html` 的截图，会非常有说服力)

## 👤 关于作者
*   **尹亚亚** - 测试开发工程师
*   **邮箱**: 516249227@qq.com