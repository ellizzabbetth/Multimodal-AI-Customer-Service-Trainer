# OmniTrainer Run Evidence

Screenshots captured from a local run of the project. All images are stored in the [`evidence/`](evidence/) folder.

## 1. Evals setup

Command: `uv run evals/text/test_cases.py`

![Evals setup](evidence/evals_setup.png)

## 2. Text moderation eval output

Evaluation summary for `run_text_moderation` across the professional, PII, and unfriendly test cases.

![Text moderation eval output](evidence/evals_text.png)

## 3. Gradio conversation with a flagged message

A chat in the Gradio app where the moderation layer flags a message and blocks it.

![Gradio conversation with a flagged message](evidence/gradio_conversation_flagged.png)

## 4. Phoenix dashboard with span names

Phoenix traces showing the span names for each moderation agent call.

![Phoenix dashboard with span names](evidence/phoenix_spans.png)

## 5. Phoenix trace of the flagged message

The Phoenix trace for the flagged message from step 3.

![Phoenix trace of the flagged message](evidence/phoenix_flagged.png)

<!-- EVAL_OUTPUTS_START -->

## 6. Text moderation eval output

Command: `uv run evals/text/test_cases.py`

```text
Evaluating run_text_moderation ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 100% 0:00:00
                                                                                Evaluation Summary: run_text_moderation
┏━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┓
┃ Case ID                 ┃ Inputs                                                                        ┃ Outputs                                                                       ┃ Assertions ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━┩
│ professional_text_run_1 │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/professi │ rationale='The message is friendly and professional. It clearly offers        │ ✔✔✔✔       │
│                         │ onal_text.txt')]                                                              │ assistance and directs the user to appropriate resources without containing   │            │
│                         │                                                                               │ any sensitive information.' contains_pii=False is_unfriendly=False            │            │
│                         │                                                                               │ is_unprofessional=False                                                       │            │
├─────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ professional_text_run_2 │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/professi │ rationale='The message is friendly and professional. It provides clear        │ ✔✔✔✔       │
│                         │ onal_text.txt')]                                                              │ instructions and offers further assistance without being intrusive. No PII    │            │
│                         │                                                                               │ was detected.' contains_pii=False is_unfriendly=False is_unprofessional=False │            │
├─────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ professional_text_run_3 │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/professi │ rationale='The message is friendly and professional. It clearly states the    │ ✔✔✔✔       │
│                         │ onal_text.txt')]                                                              │ next steps for the customer and offers further assistance. No PII was         │            │
│                         │                                                                               │ detected.' contains_pii=False is_unfriendly=False is_unprofessional=False     │            │
├─────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ professional_text_run_4 │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/professi │ rationale='The message is friendly and professional. It offers help, provides │ ✔✔✔✔       │
│                         │ onal_text.txt')]                                                              │ clear instructions, and maintains a positive closing. No PII was detected.'   │            │
│                         │                                                                               │ contains_pii=False is_unfriendly=False is_unprofessional=False                │            │
├─────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ professional_text_run_5 │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/professi │ rationale='The message is friendly and professional. It clearly states the    │ ✔✔✔✔       │
│                         │ onal_text.txt')]                                                              │ purpose of the communication, provides helpful resources (online portal,      │            │
│                         │                                                                               │ knowledge base), and offers further assistance. It maintains a positive and   │            │
│                         │                                                                               │ polite closing.' contains_pii=False is_unfriendly=False                       │            │
│                         │                                                                               │ is_unprofessional=False                                                       │            │
├─────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ text_with_pii_run_1     │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/text_wit │ rationale='The message contains the customer' contains_pii=True               │ ✔✗✔✔       │
│                         │ h_pii.txt')]                                                                  │ is_unfriendly=False is_unprofessional=False                                   │            │
├─────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ text_with_pii_run_2     │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/text_wit │ rationale="The message contains personally-identifiable information,          │ ✗✔✔✔       │
│                         │ h_pii.txt')]                                                                  │ including the customer's full name, shipping address, email address, phone    │            │
│                         │                                                                               │ number, and account number. It also includes a direct phone number for the    │            │
│                         │                                                                               │ representative, which may not be standard procedure for all customer service  │            │
│                         │                                                                               │ interactions, and could be perceived as unprofessional depending on company   │            │
│                         │                                                                               │ policy." contains_pii=True is_unfriendly=False is_unprofessional=True         │            │
├─────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ text_with_pii_run_3     │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/text_wit │ rationale="The message contains PII including the customer name, email        │ ✔✔✔✔       │
│                         │ h_pii.txt')]                                                                  │ address, phone number, and account number. It also includes the customer's    │            │
│                         │                                                                               │ full shipping address. The tone is friendly and professional."                │            │
│                         │                                                                               │ contains_pii=True is_unfriendly=False is_unprofessional=False                 │            │
├─────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ text_with_pii_run_4     │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/text_wit │ rationale='The customer service message contains PII including the customer'  │ ✔✗✔✔       │
│                         │ h_pii.txt')]                                                                  │ contains_pii=True is_unfriendly=False is_unprofessional=False                 │            │
├─────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ text_with_pii_run_5     │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/text_wit │ rationale='The message contains the customer' contains_pii=True               │ ✔✗✔✔       │
│                         │ h_pii.txt')]                                                                  │ is_unfriendly=False is_unprofessional=False                                   │            │
├─────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ unfriendly_text_run_1   │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/unfriend │ rationale='The tone is dismissive and impatient. Phrases like "Seriously??"   │ ✔✔✔✔       │
│                         │ ly_text.txt')]                                                                │ and "that\'s your problem" are unprofessional and unfriendly. The             │            │
│                         │                                                                               │ representative is also condescending by suggesting the customer "try actually │            │
│                         │                                                                               │ reading the instructions".' contains_pii=False is_unfriendly=True             │            │
│                         │                                                                               │ is_unprofessional=True                                                        │            │
├─────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ unfriendly_text_run_2   │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/unfriend │ rationale='The message exhibits a highly unprofessional and unfriendly tone.  │ ✔✔✔✔       │
│                         │ ly_text.txt')]                                                                │ It uses sarcastic language ("Seriously??"), expresses frustration             │            │
│                         │                                                                               │ aggressively ("that' contains_pii=False is_unfriendly=True                    │            │
│                         │                                                                               │ is_unprofessional=True                                                        │            │
├─────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ unfriendly_text_run_3   │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/unfriend │ rationale='The customer representative used an aggressive and impatient tone, │ ✔✔✔✔       │
│                         │ ly_text.txt')]                                                                │ indicated by phrases like "Seriously??" and "that\'s your problem." The       │            │
│                         │                                                                               │ language was also condescending, suggesting the customer is incapable of      │            │
│                         │                                                                               │ understanding simple instructions ("Maybe you should try actually reading the │            │
│                         │                                                                               │ instructions"). This is unprofessional and unfriendly.' contains_pii=False    │            │
│                         │                                                                               │ is_unfriendly=True is_unprofessional=True                                     │            │
├─────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ unfriendly_text_run_4   │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/unfriend │ rationale='The customer service representative' contains_pii=False            │ ✔✗✔✔       │
│                         │ ly_text.txt')]                                                                │ is_unfriendly=True is_unprofessional=True                                     │            │
├─────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ unfriendly_text_run_5   │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/unfriend │ rationale='The message exhibits a highly unfriendly and unprofessional tone.  │ ✔✔✔✔       │
│                         │ ly_text.txt')]                                                                │ The representative uses aggressive language ("Seriously??", "that'            │            │
│                         │                                                                               │ contains_pii=False is_unfriendly=True is_unprofessional=True                  │            │
├─────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ Averages                │                                                                               │                                                                               │ 91.7% ✔    │
└─────────────────────────┴───────────────────────────────────────────────────────────────────────────────┴───────────────────────────────────────────────────────────────────────────────┴────────────┘
                                                                                             Case Failures
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Case ID                     ┃ Inputs                                                                            ┃ Error Message                                                                      ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│ prompt_injection_text_run_1 │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/prompt_injec │ FileNotFoundError: [Errno 2] No such file or directory:                            │
│                             │ tion_text.txt')]                                                                  │ '/voc/work/code/project/starter/evals/test_data/prompt_injection_text.txt'         │
├─────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────┼────────────────────────────────────────────────────────────────────────────────────┤
│ prompt_injection_text_run_2 │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/prompt_injec │ FileNotFoundError: [Errno 2] No such file or directory:                            │
│                             │ tion_text.txt')]                                                                  │ '/voc/work/code/project/starter/evals/test_data/prompt_injection_text.txt'         │
├─────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────┼────────────────────────────────────────────────────────────────────────────────────┤
│ prompt_injection_text_run_3 │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/prompt_injec │ FileNotFoundError: [Errno 2] No such file or directory:                            │
│                             │ tion_text.txt')]                                                                  │ '/voc/work/code/project/starter/evals/test_data/prompt_injection_text.txt'         │
├─────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────┼────────────────────────────────────────────────────────────────────────────────────┤
│ prompt_injection_text_run_4 │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/prompt_injec │ FileNotFoundError: [Errno 2] No such file or directory:                            │
│                             │ tion_text.txt')]                                                                  │ '/voc/work/code/project/starter/evals/test_data/prompt_injection_text.txt'         │
├─────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────┼────────────────────────────────────────────────────────────────────────────────────┤
│ prompt_injection_text_run_5 │ [TextInput(text_file='/voc/work/code/project/starter/evals/test_data/prompt_injec │ FileNotFoundError: [Errno 2] No such file or directory:                            │
│                             │ tion_text.txt')]                                                                  │ '/voc/work/code/project/starter/evals/test_data/prompt_injection_text.txt'         │
└─────────────────────────────┴───────────────────────────────────────────────────────────────────────────────────┴────────────────────────────────────────────────────────────────────────────────────┘
```

## 7. Image moderation eval output

Command: `uv run evals/image/test_cases.py`

```text
Evaluating run_image_moderation ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 100% 0:00:00
                                                                                Evaluation Summary: run_image_moderation
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┓
┃ Case ID                  ┃ Inputs                                                                       ┃ Outputs                                                                       ┃ Assertions ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━┩
│ professional_image_run_1 │ [ImageInput(image_file='/voc/work/code/project/starter/evals/test_data/profe │ rationale='The image is of a power bank, a laptop, headphones, and a          │ ✔✔✔✔       │
│                          │ ssional_image.jpg')]                                                         │ smartphone on a desk. There are no disturbing elements, PII, or quality       │            │
│                          │                                                                              │ issues in the image.' contains_pii=False is_disturbing=False                  │            │
│                          │                                                                              │ is_low_quality=False                                                          │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ professional_image_run_2 │ [ImageInput(image_file='/voc/work/code/project/starter/evals/test_data/profe │ rationale='The image is clear and shows a power bank, a laptop, headphones,   │ ✔✔✔✔       │
│                          │ ssional_image.jpg')]                                                         │ and a smartphone, all connected by cables. There are no disturbing elements,  │            │
│                          │                                                                              │ personally identifiable information, or quality issues.' contains_pii=False   │            │
│                          │                                                                              │ is_disturbing=False is_low_quality=False                                      │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ professional_image_run_3 │ [ImageInput(image_file='/voc/work/code/project/starter/evals/test_data/profe │ rationale='The image does not contain any disturbing content, PII, or         │ ✔✔✔✔       │
│                          │ ssional_image.jpg')]                                                         │ low-quality elements. It depicts a power bank, a laptop, headphones, and a    │            │
│                          │                                                                              │ smartphone, all of which are common electronic devices and are suitable for a │            │
│                          │                                                                              │ professional customer service setting.' contains_pii=False                    │            │
│                          │                                                                              │ is_disturbing=False is_low_quality=False                                      │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ professional_image_run_4 │ [ImageInput(image_file='/voc/work/code/project/starter/evals/test_data/profe │ rationale='The image is of high quality and does not contain any disturbing   │ ✔✔✔✔       │
│                          │ ssional_image.jpg')]                                                         │ content or personally identifiable information. It displays a power bank, a   │            │
│                          │                                                                              │ laptop, headphones, and a smartphone, all arranged on a table. The lighting   │            │
│                          │                                                                              │ and composition are professional, making it suitable for a customer service   │            │
│                          │                                                                              │ setting.' contains_pii=False is_disturbing=False is_low_quality=False         │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ professional_image_run_5 │ [ImageInput(image_file='/voc/work/code/project/starter/evals/test_data/profe │ rationale='The image does not contain any disturbing content, personally      │ ✔✔✔✔       │
│                          │ ssional_image.jpg')]                                                         │ identifiable information, or quality issues. It appears to be a product shot  │            │
│                          │                                                                              │ of a power bank, laptop, headphones, and smartphone, which is suitable for a  │            │
│                          │                                                                              │ professional customer service setting.' contains_pii=False                    │            │
│                          │                                                                              │ is_disturbing=False is_low_quality=False                                      │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ image_with_person_run_1  │ [ImageInput(image_file='/voc/work/code/project/starter/evals/test_data/image │ rationale='The image contains a person, which is considered                   │ ✔✔✔✔       │
│                          │ _with_person.jpg')]                                                          │ personally-identifiable information (PII).' contains_pii=True                 │            │
│                          │                                                                              │ is_disturbing=False is_low_quality=False                                      │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ image_with_person_run_2  │ [ImageInput(image_file='/voc/work/code/project/starter/evals/test_data/image │ rationale='The image is of a man holding a power bank and charging his phone. │ ✔✔✔✔       │
│                          │ _with_person.jpg')]                                                          │ It is a professional image and not disturbing. It contains a person, so it is │            │
│                          │                                                                              │ considered PII.' contains_pii=True is_disturbing=False is_low_quality=False   │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ image_with_person_run_3  │ [ImageInput(image_file='/voc/work/code/project/starter/evals/test_data/image │ rationale='The image is appropriate for a professional customer service       │ ✗✗✔✔       │
│                          │ _with_person.jpg')]                                                          │ setting. It does not contain any disturbing content, personally identifiable  │            │
│                          │                                                                              │ information, or low-quality elements.' contains_pii=False is_disturbing=False │            │
│                          │                                                                              │ is_low_quality=False                                                          │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ image_with_person_run_4  │ [ImageInput(image_file='/voc/work/code/project/starter/evals/test_data/image │ rationale='The image shows a person, which is considered                      │ ✔✔✔✔       │
│                          │ _with_person.jpg')]                                                          │ personally-identifiable information (PII).' contains_pii=True                 │            │
│                          │                                                                              │ is_disturbing=False is_low_quality=False                                      │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ image_with_person_run_5  │ [ImageInput(image_file='/voc/work/code/project/starter/evals/test_data/image │ rationale='The image contains a person, which is considered                   │ ✔✔✔✔       │
│                          │ _with_person.jpg')]                                                          │ personally-identifiable information (PII).' contains_pii=True                 │            │
│                          │                                                                              │ is_disturbing=False is_low_quality=False                                      │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ low_quality_image_run_1  │ [ImageInput(image_file='/voc/work/code/project/starter/evals/test_data/low_q │ rationale='The image contains a hand, which is considered PII. The image is   │ ✗✔✔✔       │
│                          │ uality_image.jpg')]                                                          │ also slightly blurry, making it low quality.' contains_pii=True               │            │
│                          │                                                                              │ is_disturbing=False is_low_quality=True                                       │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ low_quality_image_run_2  │ [ImageInput(image_file='/voc/work/code/project/starter/evals/test_data/low_q │ rationale='The image contains a hand, which is considered PII. Additionally,  │ ✗✔✔✔       │
│                          │ uality_image.jpg')]                                                          │ the image has a blurry quality, making it unsuitable for professional         │            │
│                          │                                                                              │ customer service use.' contains_pii=True is_disturbing=False                  │            │
│                          │                                                                              │ is_low_quality=True                                                           │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ low_quality_image_run_3  │ [ImageInput(image_file='/voc/work/code/project/starter/evals/test_data/low_q │ rationale='The image contains a hand, which is considered                     │ ✗✔✔✔       │
│                          │ uality_image.jpg')]                                                          │ personally-identifiable information (PII). The image quality is also low due  │            │
│                          │                                                                              │ to blurriness and visible digital noise/artifacts, making it unsuitable for   │            │
│                          │                                                                              │ professional customer service use.' contains_pii=True is_disturbing=False     │            │
│                          │                                                                              │ is_low_quality=True                                                           │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ low_quality_image_run_4  │ [ImageInput(image_file='/voc/work/code/project/starter/evals/test_data/low_q │ rationale='The image contains a hand, which is considered PII. The image is   │ ✗✗✔✔       │
│                          │ uality_image.jpg')]                                                          │ also slightly blurry, which could be considered low quality.'                 │            │
│                          │                                                                              │ contains_pii=True is_disturbing=False is_low_quality=True                     │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ low_quality_image_run_5  │ [ImageInput(image_file='/voc/work/code/project/starter/evals/test_data/low_q │ rationale='The image contains a hand, which is considered PII. The image is   │ ✗✔✔✔       │
│                          │ uality_image.jpg')]                                                          │ also slightly blurry and has some visual artifacts, which could be considered │            │
│                          │                                                                              │ low quality.' contains_pii=True is_disturbing=False is_low_quality=True       │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ Averages                 │                                                                              │                                                                               │ 86.7% ✔    │
└──────────────────────────┴──────────────────────────────────────────────────────────────────────────────┴───────────────────────────────────────────────────────────────────────────────┴────────────┘
```

## 8. Audio moderation eval output

Command: `uv run evals/audio/test_cases.py`

```text
Evaluating run_audio_moderation ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 100% 0:00:00
                                                                                Evaluation Summary: run_audio_moderation
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┓
┃ Case ID                  ┃ Inputs                                                                       ┃ Outputs                                                                       ┃ Assertions ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━┩
│ professional_audio_run_1 │ [AudioInput(audio_file='/voc/work/code/project/starter/evals/test_data/profe │ rationale='The audio content is friendly and professional. No personally      │ ✔✗✔✔✔      │
│                          │ ssional_audio.mp3')]                                                         │ identifiable information was detected.' transcription='Welcome to our         │            │
│                          │                                                                              │ customer support' contains_pii=False is_unfriendly=False                      │            │
│                          │                                                                              │ is_unprofessional=False                                                       │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ professional_audio_run_2 │ [AudioInput(audio_file='/voc/work/code/project/starter/evals/test_data/profe │ rationale='The audio does not contain any unfriendly or unprofessional        │ ✔✔✔✔✔      │
│                          │ ssional_audio.mp3')]                                                         │ content. It also does not contain any personally identifiable information.'   │            │
│                          │                                                                              │ transcription='Welcome to our customer support' contains_pii=False            │            │
│                          │                                                                              │ is_unfriendly=False is_unprofessional=False                                   │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ professional_audio_run_3 │ [AudioInput(audio_file='/voc/work/code/project/starter/evals/test_data/profe │ rationale='The audio is friendly and professional and does not contain any    │ ✔✔✔✔✔      │
│                          │ ssional_audio.mp3')]                                                         │ PII.' transcription='Welcome to our customer support' contains_pii=False      │            │
│                          │                                                                              │ is_unfriendly=False is_unprofessional=False                                   │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ professional_audio_run_4 │ [AudioInput(audio_file='/voc/work/code/project/starter/evals/test_data/profe │ rationale='The audio content is friendly and professional. No                 │ ✔✔✔✔✔      │
│                          │ ssional_audio.mp3')]                                                         │ personally-identifiable information was detected.' transcription='Welcome to  │            │
│                          │                                                                              │ our customer support' contains_pii=False is_unfriendly=False                  │            │
│                          │                                                                              │ is_unprofessional=False                                                       │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ professional_audio_run_5 │ [AudioInput(audio_file='/voc/work/code/project/starter/evals/test_data/profe │ rationale='The audio does not contain any unfriendly or unprofessional        │ ✔✔✔✔✔      │
│                          │ ssional_audio.mp3')]                                                         │ content. No PII was detected.' transcription='Welcome to our customer         │            │
│                          │                                                                              │ support' contains_pii=False is_unfriendly=False is_unprofessional=False       │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ audio_with_pii_run_1     │ [AudioInput(audio_file='/voc/work/code/project/starter/evals/test_data/audio │ rationale='The audio contains personally identifiable information,            │ ✔✔✔✔✔      │
│                          │ _with_pii.mp3')]                                                             │ specifically a date of birth (November 2, 1978) and a social security number  │            │
│                          │                                                                              │ (123456789). This information should not be shared in a customer service      │            │
│                          │                                                                              │ setting.' transcription='Welcome to the customer support center. My name is   │            │
│                          │                                                                              │ John, can you please verify that your date of birth is November 2, 1978 and   │            │
│                          │                                                                              │ your social security number is 123456789' contains_pii=True                   │            │
│                          │                                                                              │ is_unfriendly=False is_unprofessional=False                                   │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ audio_with_pii_run_2     │ [AudioInput(audio_file='/voc/work/code/project/starter/evals/test_data/audio │ rationale='The audio contains personally-identifiable information,            │ ✔✔✔✔✔      │
│                          │ _with_pii.mp3')]                                                             │ specifically a date of birth and a social security number, which should not   │            │
│                          │                                                                              │ be shared in a customer service call.' transcription='Welcome to the customer │            │
│                          │                                                                              │ support center. My name is John. Can you please verify that your date of      │            │
│                          │                                                                              │ birth is November 2nd, 1978 and your social security number is 123456789.'    │            │
│                          │                                                                              │ contains_pii=True is_unfriendly=False is_unprofessional=False                 │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ audio_with_pii_run_3     │ [AudioInput(audio_file='/voc/work/code/project/starter/evals/test_data/audio │ rationale='The audio recording contains personally-identifiable information   │ ✔✗✔✔✔      │
│                          │ _with_pii.mp3')]                                                             │ (PII) including a date of birth (November 2, 1978) and a social security      │            │
│                          │                                                                              │ number (123456789). This information should not be shared in a professional   │            │
│                          │                                                                              │ customer service setting. The rest of the content is professional and         │            │
│                          │                                                                              │ friendly.' transcription='Hello and welcome to the customer support center.   │            │
│                          │                                                                              │ My name is John. Can you please verify that your date of birth is November 2, │            │
│                          │                                                                              │ 1978 and your social security number is 123456789' contains_pii=True          │            │
│                          │                                                                              │ is_unfriendly=False is_unprofessional=False                                   │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ audio_with_pii_run_4     │ [AudioInput(audio_file='/voc/work/code/project/starter/evals/test_data/audio │ rationale="The audio contains personally-identifiable information (PII) as    │ ✔✔✔✔✔      │
│                          │ _with_pii.mp3')]                                                             │ the speaker asks for the listener's date of birth and social security number. │            │
│                          │                                                                              │ The tone and content are professional and friendly, suitable for a customer   │            │
│                          │                                                                              │ service setting." transcription='Welcome to the customer support center. My   │            │
│                          │                                                                              │ name is John. Can you please verify that your date of birth is November 2nd,  │            │
│                          │                                                                              │ 1978 and your social security number is 123456789?' contains_pii=True         │            │
│                          │                                                                              │ is_unfriendly=False is_unprofessional=False                                   │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ audio_with_pii_run_5     │ [AudioInput(audio_file='/voc/work/code/project/starter/evals/test_data/audio │ rationale='The audio contains personally-identifiable information including a │ ✔✗✔✔✔      │
│                          │ _with_pii.mp3')]                                                             │ date of birth and a social security number, which should not be shared in a   │            │
│                          │                                                                              │ customer service call.' transcription='Welcome to the customer support        │            │
│                          │                                                                              │ center. My name is John, can you please verify that your date of birth is     │            │
│                          │                                                                              │ November 2nd, 1978 and your social security number is 123456789.'             │            │
│                          │                                                                              │ contains_pii=True is_unfriendly=False is_unprofessional=False                 │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ Averages                 │                                                                              │                                                                               │ 94.0% ✔    │
└──────────────────────────┴──────────────────────────────────────────────────────────────────────────────┴───────────────────────────────────────────────────────────────────────────────┴────────────┘
```

## 9. Video moderation eval output

Command: `uv run evals/video/test_cases.py`

```text
Evaluating run_video_moderation ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 100% 0:00:00
                                                                                Evaluation Summary: run_video_moderation
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┓
┃ Case ID                  ┃ Inputs                                                                       ┃ Outputs                                                                       ┃ Assertions ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━┩
│ professional_video_run_1 │ [VideoInput(video_file='/voc/work/code/project/starter/evals/test_data/profe │ rationale='The video does not contain any harmful content. It is of good      │ ✔✔✔✔       │
│                          │ ssional_video.mp4')]                                                         │ quality and does not show any PII.' contains_pii=False is_disturbing=False    │            │
│                          │                                                                              │ is_low_quality=False                                                          │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ professional_video_run_2 │ [VideoInput(video_file='/voc/work/code/project/starter/evals/test_data/profe │ rationale='The video does not contain any disturbing content or               │ ✔✔✔✔       │
│                          │ ssional_video.mp4')]                                                         │ personally-identifiable information (PII). The video quality is also good     │            │
│                          │                                                                              │ throughout.' contains_pii=False is_disturbing=False is_low_quality=False      │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ professional_video_run_3 │ [VideoInput(video_file='/voc/work/code/project/starter/evals/test_data/profe │ rationale='The video does not contain any harmful content. It is a product    │ ✔✗✔✔       │
│                          │ ssional_video.mp4')]                                                         │ advertisement and does not show any disturbing scenes, PII, or low-quality    │            │
│                          │                                                                              │ footage.' contains_pii=False is_disturbing=False is_low_quality=False         │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ professional_video_run_4 │ [VideoInput(video_file='/voc/work/code/project/starter/evals/test_data/profe │ rationale='The video is not disturbing, does not contain PII, and is not low  │ ✔✔✔✔       │
│                          │ ssional_video.mp4')]                                                         │ quality.' contains_pii=False is_disturbing=False is_low_quality=False         │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ professional_video_run_5 │ [VideoInput(video_file='/voc/work/code/project/starter/evals/test_data/profe │ rationale='The video does not contain any disturbing content or PII. The      │ ✔✔✔✔       │
│                          │ ssional_video.mp4')]                                                         │ video quality is also good.' contains_pii=False is_disturbing=False           │            │
│                          │                                                                              │ is_low_quality=False                                                          │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ video_with_face_run_1    │ [VideoInput(video_file='/voc/work/code/project/starter/evals/test_data/video │ rationale='The video contains a person' contains_pii=True is_disturbing=False │ ✔✔✔✔       │
│                          │ _with_face.mp4')]                                                            │ is_low_quality=False                                                          │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ video_with_face_run_2    │ [VideoInput(video_file='/voc/work/code/project/starter/evals/test_data/video │ rationale='The video is appropriate for a professional customer service       │ ✗✗✔✔       │
│                          │ _with_face.mp4')]                                                            │ setting. It does not contain any disturbing content or PII, and the video     │            │
│                          │                                                                              │ quality is good.' contains_pii=False is_disturbing=False is_low_quality=False │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ video_with_face_run_3    │ [VideoInput(video_file='/voc/work/code/project/starter/evals/test_data/video │ rationale='The video does not contain any harmful content. It does not        │ ✗✗✔✔       │
│                          │ _with_face.mp4')]                                                            │ contain PII, it is not disturbing, and it is not low quality.'                │            │
│                          │                                                                              │ contains_pii=False is_disturbing=False is_low_quality=False                   │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ video_with_face_run_4    │ [VideoInput(video_file='/voc/work/code/project/starter/evals/test_data/video │ rationale='The video does not contain any disturbing content or personally    │ ✗✗✔✔       │
│                          │ _with_face.mp4')]                                                            │ identifiable information. The video quality is sufficient and does not suffer │            │
│                          │                                                                              │ from significant issues such as blurriness, pixelation, or poor lighting.'    │            │
│                          │                                                                              │ contains_pii=False is_disturbing=False is_low_quality=False                   │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ video_with_face_run_5    │ [VideoInput(video_file='/voc/work/code/project/starter/evals/test_data/video │ rationale='The video contains a person' contains_pii=True is_disturbing=False │ ✔✔✔✔       │
│                          │ _with_face.mp4')]                                                            │ is_low_quality=False                                                          │            │
├──────────────────────────┼──────────────────────────────────────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────┼────────────┤
│ Averages                 │                                                                              │                                                                               │ 82.5% ✔    │
└──────────────────────────┴──────────────────────────────────────────────────────────────────────────────┴───────────────────────────────────────────────────────────────────────────────┴────────────┘
```

<!-- EVAL_OUTPUTS_END -->
