"""Status model adjustments for the GoXLR Utility integration."""
from __future__ import annotations

from typing import Optional

from goxlrutilityapi.models.status import Data, Hardware, Mixer, Status, UsbDevice
from pydantic.fields import FieldInfo

MODELS_CONTAINING_USB_DEVICE = (Hardware, Mixer, Status, Data)


def allow_missing_usb_identifier() -> None:
    """Accept a status whose USB device has no identifier."""
    # GoXLR Utility on macOS sends usb_device.identifier as null, while
    # goxlrutilityapi 1.2.3 (the last working release, upstream is archived)
    # requires a string. Pydantic copies a nested model's schema into its parent
    # when the parent is built, so every parent has to be rebuilt after UsbDevice.
    UsbDevice.model_fields["identifier"] = FieldInfo(
        annotation=Optional[str],
        default=None,
    )
    UsbDevice.model_rebuild(force=True)
    for model in MODELS_CONTAINING_USB_DEVICE:
        model.model_rebuild(force=True)
