from gr00t.configs.data.embodiment_configs import register_modality_config
from gr00t.data.embodiment_tags import EmbodimentTag
from gr00t.data.types import (
    ActionConfig,
    ActionFormat,
    ActionRepresentation,
    ActionType,
    ModalityConfig,
)


dual_arm_config = {
    "video": ModalityConfig(
        delta_indices=[0],
        modality_keys=["front", "left_wrist", "right_wrist"],
    ),
    "state": ModalityConfig(
        delta_indices=[0],
        modality_keys=["arm","left_hand","right_hand"],
        sin_cos_embedding_keys=["arm"],
    ),
    "action": ModalityConfig(
        delta_indices=list(range(0, 30)),
        modality_keys=["arm","left_hand","right_hand"],
        action_configs=[
            ActionConfig(
                rep=ActionRepresentation.RELATIVE,
                type=ActionType.NON_EEF,
                format=ActionFormat.DEFAULT,
            ),
            ActionConfig(
                rep=ActionRepresentation.ABSOLUTE,
                type=ActionType.NON_EEF,
                format=ActionFormat.DEFAULT,
            ),
            ActionConfig(
                rep=ActionRepresentation.ABSOLUTE,
                type=ActionType.NON_EEF,
                format=ActionFormat.DEFAULT,
            ),
        ],
    ),
    "language": ModalityConfig(
        delta_indices=[0],
        modality_keys=["annotation.task_description"],
    ),
}

register_modality_config(dual_arm_config, embodiment_tag=EmbodimentTag.NEW_EMBODIMENT)
