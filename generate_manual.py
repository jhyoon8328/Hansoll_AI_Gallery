from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

# Create presentation
prs = Presentation()

# Define slide layouts
TITLE_SLIDE = 0
BULLET_SLIDE = 1
SECTION_HEADER = 2

# Helper function for adding title slide
def add_title_slide(prs, title_text, subtitle_text):
    slide_layout = prs.slide_layouts[TITLE_SLIDE]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = title_text
    subtitle.text = subtitle_text
    # Apply styling
    title.text_frame.paragraphs[0].font.name = 'Malgun Gothic'
    title.text_frame.paragraphs[0].font.bold = True
    subtitle.text_frame.paragraphs[0].font.name = 'Malgun Gothic'
    return slide

# Helper function for adding content slide
def add_content_slide(prs, title_text, content_list):
    slide_layout = prs.slide_layouts[BULLET_SLIDE]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    body = slide.shapes.placeholders[1]
    
    title.text = title_text
    title.text_frame.paragraphs[0].font.name = 'Malgun Gothic'
    title.text_frame.paragraphs[0].font.bold = True
    
    tf = body.text_frame
    tf.text = content_list[0]
    tf.paragraphs[0].font.name = 'Malgun Gothic'
    
    for item in content_list[1:]:
        if isinstance(item, tuple):
            # Nested bullet point
            p = tf.add_paragraph()
            p.text = item[0]
            p.level = item[1]
            p.font.name = 'Malgun Gothic'
        else:
            p = tf.add_paragraph()
            p.text = item
            p.level = 0
            p.font.name = 'Malgun Gothic'
    return slide

# Slide 1: Title
add_title_slide(
    prs, 
    "한솔섬유 AI Gallery 사용자 매뉴얼", 
    "AI를 활용한 빠르고 스마트한 업무 혁신 플랫폼\n대상: 전 임직원 (일반 사용자용)\n\nHansoll Textile"
)

# Slide 2: 목차
add_content_slide(
    prs, 
    "목차", 
    [
        "1. AI Gallery란? (소개 및 기대효과)",
        "2. 기본 화면 구성 안내",
        "3. 메뉴 탐색 및 맞춤형 뷰 설정",
        "4. 주요 편의 기능 (검색, 도움말, 파일 다운로드)",
        "5. AI 툴 실행 방법 안내",
        "6. 문의 및 지원"
    ]
)

# Slide 3: 1. AI Gallery란?
add_content_slide(
    prs, 
    "1. AI Gallery란?", 
    [
        "AI가 만드는 새로운 업무 환경",
        ("개념: 한솔섬유 임직원들의 반복 업무를 자동화하고 데이터를 효율적으로 활용할 수 있도록 돕는 사내 맞춤형 통합 AI 플랫폼", 1),
        "주요 기대 효과:",
        ("업무 생산성 향상: 더 빠르고 정확한 업무 처리", 1),
        ("단순 반복 업무 감소: 더 가치 있고 창의적인 일에 집중", 1),
        ("의사결정 속도 향상: 데이터 기반의 신속한 판단 지원", 1)
    ]
)

# Slide 4: 2. 기본 화면 구성 안내
add_content_slide(
    prs, 
    "2. 기본 화면 구성 안내", 
    [
        "대시보드 메인 화면 구성",
        ("좌측 사이드바 (메뉴 영역): 부서별, 카테고리별로 등록된 다양한 AI 툴 리스트 확인 및 선택", 1),
        ("상단 메뉴바 (유틸리티): 메뉴 검색창, 회사(본사/해외) 필터, 프로필 및 로그아웃 버튼 위치", 1),
        ("중앙 메인 화면 (작업 영역): 선택한 메뉴의 상세 개요화면 또는 실제 AI 툴이 실행되는 작업 공간", 1),
        "(※ 각 위치의 기능은 로그인 후 메인 화면에서 바로 확인하실 수 있습니다.)"
    ]
)

# Slide 5: 3. 메뉴 탐색 및 맞춤형 뷰 설정
add_content_slide(
    prs, 
    "3. 메뉴 탐색 및 맞춤형 뷰 설정", 
    [
        "나에게 필요한 메뉴를 더 쉽게!",
        ("카테고리 탐색: 좌측 사이드바에서 본인의 부서나 관심 있는 카테고리(예: IT부, 사업3부 등)를 클릭", 1),
        ("새로운 기능 확인: 메뉴 이름 옆에 표시된 🔴 'N' (New) 뱃지를 통해 신규 AI 툴 바로 확인", 1),
        ("본사/해외 필터링: 상단 [본사 / 해외] 토글 버튼을 활용해 맞춤형 메뉴만 필터링", 1)
    ]
)

# Slide 6: 4. 주요 편의 기능 (검색 및 도움말)
add_content_slide(
    prs, 
    "4. 주요 편의 기능 (검색 및 도움말)", 
    [
        "필요한 툴을 빠르게 찾고, 쉽게 이해하세요",
        "통합 검색 기능 (Global Search):",
        ("상단 중앙 돋보기 아이콘 창에 키워드를 입력하여 메뉴 검색", 1),
        ("검색 결과 화면에서 툴 이름과 간단한 설명 확인 가능", 1),
        "메뉴 도움말 (Tooltip):",
        ("메뉴 이름 우측의 물음표(?) 아이콘에 마우스를 올리거나 클릭", 1),
        ("해당 AI 툴의 역할 및 사용 방법에 대한 상세 설명 팝업", 1)
    ]
)

# Slide 7: 4. 주요 편의 기능 (첨부파일)
add_content_slide(
    prs, 
    "4. 주요 편의 기능 (첨부파일 다운로드)", 
    [
        "매뉴얼 및 양식 파일 다운로드",
        "우측 하단 첨부파일 버튼:",
        ("특정 AI 툴 진입 시, 우측 하단에 떠 있는 '첨부파일' 📎 버튼 확인", 1),
        ("클릭 시 해당 툴에 필요한 세부 매뉴얼, 양식 파일을 즉시 다운로드", 1),
        ("(※ 첨부파일이 없는 메뉴에는 버튼이 나타나지 않습니다.)", 1)
    ]
)

# Slide 8: 5. AI 툴 실행 방법 안내
add_content_slide(
    prs, 
    "5. AI 툴 실행 방법 안내", 
    [
        "메뉴 특성에 따른 3가지 실행 방식",
        ("내부 화면 실행: 메뉴 클릭 시 중앙 작업 영역에서 즉시 실행 (예: 좌석배치도 등)", 1),
        ("외부 연동 툴: 보안을 위해 새 창(팝업)으로 열림. 안내 화면에서 [이동하기] 클릭 (예: Claude.ai)", 1),
        ("PC 실행형 툴 (.bat 파일 실행):", 1),
        ("무거운 파이썬 기반 툴 (예: CMPH Recap Tool 등)", 2),
        ("안내에 따라 [다운로드] 버튼 클릭 후 다운받은 파일 더블클릭 실행", 2),
        ("(크롬 다운로드 경고창 발생 시 '안전/유지' 선택)", 2)
    ]
)

# Slide 9: 6. 맺음말 및 지원
add_content_slide(
    prs, 
    "6. 맺음말 및 지원", 
    [
        "각 부서의 AI 도전이 한솔섬유의 미래를 만듭니다",
        ("AI Gallery는 임직원의 아이디어로 지속 발전하는 플랫폼입니다.", 1),
        ("사용 중 오류 발생 또는 새로운 기능 제안 시 [IT부 / 관리자]에게 문의해주세요.", 1),
        "감사합니다."
    ]
)

# Save the presentation
prs.save('Hansoll_AI_Gallery_Manual.pptx')
print("Presentation saved as Hansoll_AI_Gallery_Manual.pptx")
