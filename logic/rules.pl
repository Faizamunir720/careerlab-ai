% rules.pl - Career Logic Rules
% This Knowledge Base mirrors the application's Python Data Layer.

% -----------------------------------------------------------------------------
% SKILL DEFINITIONS
% -----------------------------------------------------------------------------
skill(python).
skill(pytorch_tensorflow).
skill(linear_algebra).
skill(calculus).
skill(probability_stats).
skill(research_methodology).
skill(nlp).
skill(computer_vision).
skill(paper_writing).
skill(c_plus_plus).
skill(sql).
skill(docker).
skill(scikit_learn).
skill(deep_learning).
skill(cloud_platforms).
skill(mlops).
skill(data_pipelines).
skill(git).
skill(r_lang).
skill(statistics).
skill(data_visualization).
skill(machine_learning).
skill(communication).
skill(experiment_design).
skill(spark_hadoop).
skill(data_warehousing).
skill(etl_pipelines).
skill(scala_java).
skill(product_strategy).
skill(ai_fundamentals).
skill(data_analysis).
skill(stakeholder_mgmt).
skill(agile).
skill(ux_basics).
skill(llm_architecture).
skill(creative_writing).
skill(logic_reasoning).
skill(api_integration).
skill(java_go).
skill(rest_apis).
skill(system_design).
skill(testing).
skill(javascript).
skill(react_vue).
skill(html_css).
skill(typescript).
skill(ux_ui_principles).
skill(responsiveness).
skill(web_performance).
skill(node_js_python).
skill(devops_basics).
skill(swift).
skill(swiftui_uikit).
skill(xcode).
skill(core_data).
skill(human_interface_guidelines).
skill(linux).
skill(kubernetes).
skill(ci_cd).
skill(terraform).
skill(python_go).
skill(networking).
skill(risk_analysis).
skill(siem_tools).
skill(incident_response).
skill(python_scripting).
skill(ethical_hacking).
skill(web_security).
skill(report_writing).
skill(security_best_practices).
skill(cost_management).
skill(user_research).
skill(prioritization).
skill(project_management).
skill(risk_management).
skill(software_architecture_basics).
skill(excel_sheets).
skill(requirements_gathering).
skill(process_modelling).
skill(figma_sketch).
skill(prototyping).
skill(interaction_design).
skill(visual_design).
skill(html_css_basics).
skill(solidity_rust).
skill(cryptography_basics).
skill(smart_contracts).
skill(web3_js).
skill(distributed_systems).
skill(ros).
skill(control_theory).
skill(seo_sem).
skill(content_strategy).
skill(data_analytics).
skill(social_media_algorithms).
skill(copywriting).
skill(crm_tools).
skill(sales_negotiation).
skill(lead_generation).
skill(product_knowledge).
skill(financial_modeling).
skill(accounting).
skill(valuation).
skill(presentation).
skill(corporate_law_basics).
skill(cad_design).
skill(thermodynamics).
skill(materials_science).
skill(physics).
skill(manufacturing_processes).
skill(matlab).
skill(adobe_creative_suite).
skill(typography).
skill(branding).
skill(layout_design).


% -----------------------------------------------------------------------------
% CAREER REQUIREMENTS
% -----------------------------------------------------------------------------

% --- AI & Data ---
requires(ai_research_scientist, python).
requires(ai_research_scientist, pytorch_tensorflow).
requires(ai_research_scientist, linear_algebra).
requires(ai_research_scientist, calculus).
requires(ai_research_scientist, probability_stats).
requires(ai_research_scientist, research_methodology).
requires(ai_research_scientist, nlp).
requires(ai_research_scientist, computer_vision).
requires(ai_research_scientist, paper_writing).
requires(ai_research_scientist, c_plus_plus).

requires(machine_learning_engineer, python).
requires(machine_learning_engineer, sql).
requires(machine_learning_engineer, docker).
requires(machine_learning_engineer, linear_algebra).
requires(machine_learning_engineer, scikit_learn).
requires(machine_learning_engineer, deep_learning).
requires(machine_learning_engineer, cloud_platforms).
requires(machine_learning_engineer, mlops).
requires(machine_learning_engineer, data_pipelines).
requires(machine_learning_engineer, git).

requires(data_scientist, python).
requires(data_scientist, r_lang).
requires(data_scientist, statistics).
requires(data_scientist, sql).
requires(data_scientist, data_visualization).
requires(data_scientist, machine_learning).
requires(data_scientist, communication).
requires(data_scientist, experiment_design).

requires(data_engineer, python).
requires(data_engineer, sql).
requires(data_engineer, spark_hadoop).
requires(data_engineer, data_warehousing).
requires(data_engineer, etl_pipelines).
requires(data_engineer, cloud_platforms).
requires(data_engineer, scala_java).

requires(ai_product_manager, product_strategy).
requires(ai_product_manager, ai_fundamentals).
requires(ai_product_manager, data_analysis).
requires(ai_product_manager, stakeholder_mgmt).
requires(ai_product_manager, agile).
requires(ai_product_manager, ux_basics).

requires(prompt_engineer, llm_architecture).
requires(prompt_engineer, python).
requires(prompt_engineer, creative_writing).
requires(prompt_engineer, logic_reasoning).
requires(prompt_engineer, api_integration).

% --- Software Engineering ---
requires(backend_developer, python).
requires(backend_developer, java_go).
requires(backend_developer, sql).
requires(backend_developer, rest_apis).
requires(backend_developer, system_design).
requires(backend_developer, docker).
requires(backend_developer, testing).

requires(frontend_developer, javascript).
requires(frontend_developer, react_vue).
requires(frontend_developer, html_css).
requires(frontend_developer, typescript).
requires(frontend_developer, ux_ui_principles).
requires(frontend_developer, responsiveness).
requires(frontend_developer, web_performance).

requires(full_stack_developer, javascript).
requires(full_stack_developer, react_vue).
requires(full_stack_developer, node_js_python).
requires(full_stack_developer, sql).
requires(full_stack_developer, rest_apis).
requires(full_stack_developer, devops_basics).
requires(full_stack_developer, git).

requires(ios_developer, swift).
requires(ios_developer, swiftui_uikit).
requires(ios_developer, xcode).
requires(ios_developer, core_data).
requires(ios_developer, human_interface_guidelines).
requires(ios_developer, git).

% --- Infra & Security ---
requires(devops_engineer, linux).
requires(devops_engineer, cloud_platforms).
requires(devops_engineer, docker).
requires(devops_engineer, kubernetes).
requires(devops_engineer, ci_cd).
requires(devops_engineer, terraform).
requires(devops_engineer, python_go).

requires(cybersecurity_analyst, networking).
requires(cybersecurity_analyst, linux).
requires(cybersecurity_analyst, risk_analysis).
requires(cybersecurity_analyst, siem_tools).
requires(cybersecurity_analyst, incident_response).
requires(cybersecurity_analyst, python).

requires(penetration_tester, networking).
requires(penetration_tester, linux).
requires(penetration_tester, python_scripting).
requires(penetration_tester, ethical_hacking).
requires(penetration_tester, web_security).
requires(penetration_tester, report_writing).

requires(cloud_architect, cloud_platforms).
requires(cloud_architect, system_design).
requires(cloud_architect, networking).
requires(cloud_architect, security_best_practices).
requires(cloud_architect, communication).
requires(cloud_architect, cost_management).

% --- Business & Product ---
requires(product_manager, product_strategy).
requires(product_manager, user_research).
requires(product_manager, data_analysis).
requires(product_manager, prioritization).
requires(product_manager, communication).
requires(product_manager, agile).

requires(technical_program_manager, project_management).
requires(technical_program_manager, communication).
requires(technical_program_manager, risk_management).
requires(technical_program_manager, software_architecture_basics).
requires(technical_program_manager, agile).

requires(business_analyst, sql).
requires(business_analyst, excel_sheets).
requires(business_analyst, data_visualization).
requires(business_analyst, requirements_gathering).
requires(business_analyst, communication).
requires(business_analyst, process_modelling).

% --- Design & Creative ---
requires(product_designer_ui_ux, figma_sketch).
requires(product_designer_ui_ux, user_research).
requires(product_designer_ui_ux, prototyping).
requires(product_designer_ui_ux, interaction_design).
requires(product_designer_ui_ux, visual_design).
requires(product_designer_ui_ux, html_css_basics).

requires(graphic_designer, adobe_creative_suite).
requires(graphic_designer, visual_design).
requires(graphic_designer, typography).
requires(graphic_designer, branding).
requires(graphic_designer, layout_design).

% --- Specialized ---
requires(blockchain_developer, solidity_rust).
requires(blockchain_developer, cryptography_basics).
requires(blockchain_developer, smart_contracts).
requires(blockchain_developer, web3_js).
requires(blockchain_developer, distributed_systems).

requires(robotics_software_engineer, c_plus_plus).
requires(robotics_software_engineer, python).
requires(robotics_software_engineer, ros).
requires(robotics_software_engineer, linear_algebra).
requires(robotics_software_engineer, control_theory).
requires(robotics_software_engineer, computer_vision).

% --- Marketing & Sales ---
requires(digital_marketer, seo_sem).
requires(digital_marketer, content_strategy).
requires(digital_marketer, data_analytics).
requires(digital_marketer, social_media_algorithms).
requires(digital_marketer, copywriting).
requires(digital_marketer, crm_tools).

requires(sales_representative, sales_negotiation).
requires(sales_representative, communication).
requires(sales_representative, crm_tools).
requires(sales_representative, lead_generation).
requires(sales_representative, product_knowledge).

% --- Finance ---
requires(investment_banker, financial_modeling).
requires(investment_banker, excel_sheets).
requires(investment_banker, accounting).
requires(investment_banker, valuation).
requires(investment_banker, presentation).
requires(investment_banker, corporate_law_basics).

% --- Engineering ---
requires(mechanical_engineer, cad_design).
requires(mechanical_engineer, thermodynamics).
requires(mechanical_engineer, materials_science).
requires(mechanical_engineer, physics).
requires(mechanical_engineer, manufacturing_processes).
requires(mechanical_engineer, matlab).


% -----------------------------------------------------------------------------
% LOGIC RULES
% -----------------------------------------------------------------------------

% Feasible Career Rule
% A career is feasible if the user has a significant overlap (just a shell rule for now, logic is in Python)
feasible_career(Career, UserSkills) :-
    findall(S, requires(Career, S), ReqSkills),
    length(ReqSkills, Total),
    intersection(ReqSkills, UserSkills, Shared),
    length(Shared, Have),
    Ratio is Have / Total,
    Ratio >= 0.5.

% Recommendation Logic
recommend(Career, UserSkills, 'Highly Recommended') :-
    feasible_career(Career, UserSkills),
    findall(S, requires(Career, S), ReqSkills),
    subset(ReqSkills, UserSkills). % Perfect match

% Pivot Logic: Find careers that share at least 1 skill but are not the current one.
% This is used by the Pivot Page to validate recommendations.
pivot_option(CurrentCareer, TargetCareer) :-
    requires(CurrentCareer, Skill),
    requires(TargetCareer, Skill),
    CurrentCareer \= TargetCareer.

% Recursion: Transitive Career Path
% path_possible(X, Y) is true if there is a direct pivot or a multi-step pivot.
% This allows finding "Bridge Careers" (A -> B -> C).
path_possible(X, Y) :- pivot_option(X, Y).
path_possible(X, Z) :- pivot_option(X, Y), path_possible(Y, Z).
