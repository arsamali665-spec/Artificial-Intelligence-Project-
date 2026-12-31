# REFLECTION.md

## Project Reflection

**Project:** AI-Powered Career Guidance and Personalized Pathway Recommendation System  
**Course:** Introduction to Artificial Intelligence  
**Institution:** University of Management and Technology (UMT)

**Team Members:**
- Muhammad Arsam Arif — F2023376239
- Meekal Asif — F2024376309
- Malik Muhammad Shehryar — F2024376531

---

## 1. Project Purpose

The purpose of this project was to develop an AI-powered career guidance system that helps students explore suitable career options based on their education, academic subjects, skills, and interests.

Students often find it difficult to decide which career field to pursue because they may not have enough information about different occupations or the skills and qualifications required for them. We selected this project to address that problem by providing career recommendations and personalized skill-development pathways through one application.

The system covers multiple career fields, including technology, engineering, medicine, business, design, education, and other professional areas.

## 2. What We Learned

During the development of this project, we learned how different AI concepts can be combined to solve a practical problem.

Some important areas of learning included:

- Organizing career, skill, subject, and learning-resource information using JSON datasets.
- Connecting a Streamlit interface with separate Python modules.
- Using weighted profile matching to compare a student's profile with career requirements.
- Applying constraint satisfaction to select a shortlist of recommendations while following selection limits.
- Using IF–THEN rules to provide explanations about career alignment.
- Applying A* search to generate skill-development pathways based on missing skills and their prerequisites.

We also learned the importance of separating the user interface, knowledge base, and AI logic so that different parts of the application can be maintained independently.

## 3. Design Choices and Trade-offs

| Design choice | Reason for choosing it | Trade-off or limitation |
|---|---|---|
| Streamlit interface | Allows us to develop an interactive application using Python. | Provides less frontend customization than a fully custom web framework. |
| JSON knowledge base | Makes career and skill information easy to organize and update. | Requires manual maintenance and validation as the dataset grows. |
| Weighted recommendation matching | Allows different profile factors to contribute differently to career scores. | The selected weights may not represent every student's preferences accurately. |
| Constraint satisfaction | Helps produce a diverse shortlist while respecting selection limits. | Strict constraints can reduce the number of recommendations available. |
| A* search | Provides a structured way to find a pathway toward required career skills. | Results depend on the accuracy and completeness of skill prerequisites. |

## 4. Challenges Faced

The project required coordination between the application interface, knowledge-base data, and AI components.

One important development consideration was keeping the different modules connected correctly so that the information entered through the assessment could be used by the recommendation and pathway components.

Another consideration was organizing career information consistently. Since the system covers many different occupations, the career, skill, and subject identifiers need to match across the JSON datasets.

The project also required us to consider how recommendations should be selected when multiple careers have similar scores or when selection constraints limit the available options.

## 5. Evaluation and Testing Reflection

The application was checked during development to identify errors and verify that its main components could work together.

The testing documentation records the checks performed on the project and their reported outcomes.

The main areas considered during testing included:

- Loading the knowledge-base datasets.
- Running the career assessment.
- Generating career recommendations.
- Applying shortlist constraints.
- Displaying career-alignment explanations.
- Comparing existing and required skills.
- Generating skill-development pathways.
- Displaying relevant learning resources.

A formal quantitative comparison against a baseline recommendation system and a measured evaluation of recommendation accuracy are not documented as completed. These would be useful additions to a future evaluation.

## 6. Limitations We Recognized

The current system has several limitations:

- Career recommendations depend on the completeness and accuracy of the available knowledge-base data.
- Subject and qualification information is guidance and does not replace checking official admission requirements.
- Education matching is a soft matching factor and does not establish formal eligibility.
- Skills analysis compares selected skill IDs; it does not independently measure proficiency or verify qualifications.
- Career rules provide basic explanations and do not represent a professional career assessment.
- Learning-resource availability, prices, and requirements may change.
- The system's recommendations are intended as guidance and should not be treated as guaranteed career outcomes.

## 7. Individual Team Contributions

### Muhammad Arsam Arif
**Student ID:** F2023376239

**Contribution:** Frontend development and Streamlit interface.

Worked on the user-facing application, including the interface structure, navigation, assessment pages, and presentation of career recommendations and related information.

### Meekal Asif
**Student ID:** F2024376309

**Contribution:** Project documentation.

Worked on preparing and organizing the project documentation, including explanations of the system, its design, implementation, and supporting material.

### Malik Muhammad Shehryar
**Student ID:** F2024376531

**Contribution:** AI algorithm development.

Worked on the AI algorithms that support career recommendations, constraint-based selection, career rules, and skill-pathway generation.

## 8. Improvements for a Future Version

Several improvements could make the system more useful and reliable:

- Expanding the career knowledge base using more authoritative and regularly updated sources.
- Adding more detailed qualification and admission requirements for different countries.
- Evaluating recommendation quality using a defined dataset and measurable criteria.
- Adding user feedback to help review and improve recommendations.
- Measuring skill proficiency instead of relying only on selected skill IDs.
- Adding persistent user profiles and functional reminders.
- Improving the explanation of why particular careers receive higher recommendation scores.

## 9. Overall Reflection

This project gave us an opportunity to apply artificial intelligence concepts to a practical problem rather than studying them only in theory. We combined multiple AI techniques in one application and connected them with a user interface and a structured knowledge base.

The development process also demonstrated the importance of data organization, modular programming, testing, and documentation. Although the current system has limitations, it provides a foundation that can be expanded with more accurate career information and further evaluation.

---

*This reflection describes the implemented project, its known limitations, and the team's assigned contributions.*
