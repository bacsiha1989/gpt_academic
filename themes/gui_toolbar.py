import gradio as gr
from toolbox import get_conf

def define_gui_toolbar(AVAIL_LLM_MODELS, LLM_MODEL, INIT_SYS_PROMPT, THEME, AVAIL_THEMES, AVAIL_FONTS, ADD_WAIFU, help_menu_description, js_code_for_toggle_darkmode):
    with gr.Floating(init_x="0%", init_y="0%", visible=True, width=None, drag="forbidden", elem_id="tooltip"):
        with gr.Row():
            with gr.Tab("Tải tệp lên", elem_id="interact-panel"):
                gr.Markdown("Tải tệp hoặc tệp nén để sử dụng với tiện ích. Đường dẫn sẽ được điền vào ô nhập.")
                file_upload_2 = gr.Files(label="Chọn tệp (có thể dùng ZIP hoặc TAR)", file_count="multiple", elem_id="elem_upload_float")

            with gr.Tab("Chọn mô hình", elem_id="interact-panel"):
                md_dropdown = gr.Dropdown(AVAIL_LLM_MODELS, value=LLM_MODEL, elem_id="elem_model_sel", label="Mô hình AI").style(container=False)
                top_p = gr.Slider(minimum=-0, maximum=1.0, value=1.0, step=0.01,interactive=True, label="Top-p (nucleus sampling)", elem_id="elem_top_p")
                temperature = gr.Slider(minimum=-0, maximum=2.0, value=1.0, step=0.01, interactive=True, label="Temperature", elem_id="elem_temperature")
                max_length_sl = gr.Slider(minimum=256, maximum=1024*32, value=4096, step=128, interactive=True, label="Local LLM MaxLength", elem_id="elem_max_length_sl")
                system_prompt = gr.Textbox(show_label=True, lines=2, placeholder=f"System Prompt", label="System prompt", value=INIT_SYS_PROMPT, elem_id="elem_prompt")
                temperature.change(None, inputs=[temperature], outputs=None,
                    _js="""(temperature)=>gpt_academic_gradio_saveload("save", "elem_temperature", "js_temperature_cookie", temperature)""")
                system_prompt.change(None, inputs=[system_prompt], outputs=None,
                    _js="""(system_prompt)=>gpt_academic_gradio_saveload("save", "elem_prompt", "js_system_prompt_cookie", system_prompt)""")
                md_dropdown.change(None, inputs=[md_dropdown], outputs=None,
                    _js="""(md_dropdown)=>gpt_academic_gradio_saveload("save", "elem_model_sel", "js_md_dropdown_cookie", md_dropdown)""")

            with gr.Tab("Giao diện", elem_id="interact-panel"):
                theme_dropdown = gr.Dropdown(AVAIL_THEMES, value=THEME, label="Chủ đề").style(container=False)
                fontfamily_dropdown = gr.Dropdown(AVAIL_FONTS, value=get_conf("FONT"), elem_id="elem_fontfamily", label="Phông chữ").style(container=False)
                fontsize_slider = gr.Slider(minimum=5, maximum=25, value=15, step=1, interactive=True, label="Cỡ chữ (mặc định 15)", elem_id="elem_fontsize")
                checkboxes = gr.CheckboxGroup(["Chức năng cơ bản", "Tiện ích học thuật", "Ô nhập nổi", "Nút xóa nội dung", "Tham số tiện ích"], value=["Chức năng cơ bản", "Tiện ích học thuật"], label="Hiện hoặc ẩn khu vực", elem_id='cbs').style(container=False)
                opt = ["Tùy chỉnh chức năng", "Tiêu đề chính", "Tiêu đề phụ", "Hiện logo"]
                value=["Tiêu đề chính", "Tiêu đề phụ", "Hiện logo"]
                if ADD_WAIFU: opt += ["Hiện nhân vật Live2D"]; value += ["Hiện nhân vật Live2D"]
                checkboxes_2 = gr.CheckboxGroup(opt, value=value, label="Tùy chỉnh giao diện", elem_id='cbsc').style(container=False)
                dark_mode_btn = gr.Button("Chuyển sáng / tối ☀", variant="secondary").style(size="sm")
                dark_mode_btn.click(None, None, None, _js=js_code_for_toggle_darkmode)
                open_new_tab = gr.Button("Mở cuộc trò chuyện mới", variant="secondary").style(size="sm")
                open_new_tab.click(None, None, None, _js=f"""()=>duplicate_in_new_window()""")
                fontfamily_dropdown.select(None, inputs=[fontfamily_dropdown], outputs=None,
                    _js="""(fontfamily)=>{gpt_academic_gradio_saveload("save", "elem_fontfamily", "js_fontfamily", fontfamily); gpt_academic_change_chatbot_font(fontfamily, null, null);}""")
                fontsize_slider.change(None, inputs=[fontsize_slider], outputs=None,
                    _js="""(fontsize)=>{gpt_academic_gradio_saveload("save", "elem_fontsize", "js_fontsize", fontsize); gpt_academic_change_chatbot_font(null, fontsize, null);}""")

            with gr.Tab("Trợ giúp", elem_id="interact-panel"):
                gr.Markdown(help_menu_description)
    return checkboxes, checkboxes_2, max_length_sl, theme_dropdown, system_prompt, file_upload_2, md_dropdown, top_p, temperature
