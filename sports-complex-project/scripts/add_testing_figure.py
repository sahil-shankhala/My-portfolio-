with open('generate_full_project_report.py', 'r', encoding='utf-8') as f:
    text = f.read()

target = '    add_h2(doc, "6.2 Comprehensive Test Report")\n    add_body_p(doc, "Table 6.1 documents 20 formal test cases executed on the application, detailing testing type, inputs, expected outcomes, actual results, and verification status:")'

replacement = '''    add_h2(doc, "6.2 Comprehensive Test Report")
    add_body_p(doc, "Figure 6.1 illustrates the complete Software Testing and QA Execution Dashboard, summarizing overall test coverage, automated test suite execution, and the 100% pass verification matrix:")
    add_figure(doc, 'docs/diagrams/fig_testing_report.png', "Figure 6.1: Comprehensive Software Testing Execution Dashboard and Verification Matrix", 6.2)

    add_body_p(doc, "Table 6.1 documents 20 formal test cases executed on the application, detailing testing type, inputs, expected outcomes, actual results, and verification status:")'''

if target in text:
    text = text.replace(target, replacement, 1)
    with open('generate_full_project_report.py', 'w', encoding='utf-8') as f:
        f.write(text)
    print('[SUCCESS] Added Testing Report figure to Chapter 6!')
else:
    print('[WARN] Target not found!')
