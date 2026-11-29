"""Nhãn giao diện tiếng Việt; khóa gốc được giữ để điều phối tiện ích."""
PLUGIN_NAMES = {
'多媒体智能体':'Trợ lý đa phương tiện','虚空终端':'Điều phối tiện ích','解析整个Python项目':'Phân tích dự án Python','注释Python项目':'Tạo chú thích dự án Python',
'载入对话历史存档（先上传存档或输入路径）':'Mở cuộc trò chuyện đã lưu','删除所有本地对话历史记录（谨慎操作）':'Xóa tất cả lịch sử trò chuyện trên máy (thận trọng)',
'清除所有缓存文件（谨慎操作）':'Xóa toàn bộ tệp đệm (thận trọng)','生成多种Mermaid图表(从当前对话或路径(.pdf/.md/.docx)中生产图表）':'Tạo biểu đồ Mermaid từ cuộc trò chuyện hoặc tài liệu',
'Arxiv论文翻译':'Dịch bài báo arXiv','批量总结Word文档':'Tóm tắt nhiều tài liệu Word','解析整个Matlab项目':'Phân tích dự án MATLAB','解析整个C++项目头文件':'Phân tích tệp header C++',
'解析整个C++项目（.cpp/.hpp/.c/.h）':'Phân tích dự án C++','解析整个Go项目':'Phân tích dự án Go','解析整个Rust项目':'Phân tích dự án Rust','解析整个Java项目':'Phân tích dự án Java',
'解析整个前端项目（js,ts,css等）':'Phân tích dự án giao diện web','解析整个Lua项目':'Phân tích dự án Lua','解析整个CSharp项目':'Phân tích dự án C#','解析Jupyter Notebook文件':'Phân tích Jupyter Notebook',
'读Tex论文写摘要':'Đọc bài báo TeX và viết tóm tắt','翻译README或MD':'Dịch README hoặc Markdown sang tiếng Trung','翻译Markdown或README（支持Github链接）':'Dịch Markdown hoặc README từ liên kết GitHub',
'批量生成函数注释':'Tạo chú thích hàm hàng loạt','保存当前的对话':'Lưu cuộc trò chuyện','[多线程Demo]解析此项目本身（源码自译解）':'Phân tích mã nguồn dự án này',
'查互联网后回答':'Tìm trên mạng và trả lời','历史上的今天':'Ngày này trong lịch sử','PDF论文翻译':'Dịch bài báo PDF sang tiếng Trung','询问多个GPT模型':'Hỏi nhiều mô hình AI',
'批量总结PDF文档':'Tóm tắt nhiều tài liệu PDF','谷歌学术检索助手（输入谷歌学术搜索页url）':'Trợ lý tìm kiếm Google Scholar','理解PDF文档内容 （模仿ChatPDF）':'Hỏi đáp nội dung PDF',
'英文Latex项目全文润色（输入路径或上传压缩包）':'Biên tập toàn văn LaTeX tiếng Anh','中文Latex项目全文润色（输入路径或上传压缩包）':'Biên tập toàn văn LaTeX tiếng Trung',
'批量Markdown中译英（输入路径或上传压缩包）':'Dịch Markdown từ tiếng Trung sang tiếng Anh','Latex英文纠错+高亮修正位置 [需Latex]':'Sửa lỗi tiếng Anh LaTeX và đánh dấu thay đổi',
'📚Arxiv论文精细翻译（输入arxivID）[需Latex]':'📚 Dịch bài arXiv (cần LaTeX)','📚本地Latex论文精细翻译（上传Latex项目）[需Latex]':'📚 Dịch bài LaTeX trên máy (cần LaTeX)',
'PDF翻译中文并重新编译PDF（上传PDF）[需Latex]':'Dịch PDF sang tiếng Trung và biên dịch lại (cần LaTeX)', '批量文件询问 (支持自定义总结各种文件)':'Hỏi đáp và tóm tắt nhiều tệp',
'🎨图片生成（DALLE2/DALLE3, 使用前切换到GPT系列模型）':'🎨 Tạo ảnh với DALL·E','🎨图片修改_DALLE2 （使用前请切换模型到GPT系列）':'🎨 Chỉnh sửa ảnh với DALL·E 2',
'一键下载arxiv论文并翻译摘要（先在input输入编号，如1812.10695）':'Tải bài arXiv và dịch tóm tắt','解析项目源代码（手动指定和筛选源代码文件类型）':'Phân tích mã nguồn theo loại tệp',
'询问多个GPT模型（手动指定询问哪些模型）':'Hỏi các mô hình AI được chọn','批量总结音视频（输入路径或上传压缩包）':'Tóm tắt nhiều tệp âm thanh và video','数学动画生成（Manim）':'Tạo hoạt hình toán học với Manim',
'Markdown翻译（指定翻译成何种语言）':'Dịch Markdown sang ngôn ngữ được chọn','构建知识库（先上传文件素材,再运行此插件）':'Tạo kho kiến thức từ tài liệu','知识库文件注入（构建知识库后,再运行此插件）':'Thêm tệp vào kho kiến thức',
'交互功能模板Demo函数（查找wallhaven.cc的壁纸）':'Ví dụ tiện ích tìm ảnh nền','实时语音对话':'Trò chuyện bằng giọng nói','精准翻译PDF文档（NOUGAT）':'Dịch tài liệu PDF với NOUGAT',
'动态代码解释器（CodeInterpreter）':'Trình thông dịch mã','Rag智能召回':'Truy xuất từ kho kiến thức (RAG)','速读论文':'Đọc nhanh bài báo',
}
GROUP_NAMES = {'对话':'Trò chuyện','编程':'Lập trình','学术':'Học thuật','智能体':'Trợ lý AI'}
