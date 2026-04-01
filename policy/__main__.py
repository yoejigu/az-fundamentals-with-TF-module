from pulumi_policy import (
    EnforcementLevel,
    PolicyPack,
    ReportViolation,
    ResourceValidationArgs,
    ResourceValidationPolicy,
)

def vm_location_validator(args: ResourceValidationArgs, report_violation: ReportViolation):
    if args.resource_type == "azure-native:compute:VirtualMachine":
        vm_location = args.props.get("location")
        if vm_location == "westus2" :
            report_violation(
                "Azure VM for dev stacks should be created in eastus2. ")

vm_location_checker = ResourceValidationPolicy(
    name="vm_location",
    description="Prevents creating vms that are not in the east region for dev stacks.",
    validate=vm_location_validator,
)

PolicyPack(
    name="ytejigu-azure-python",
    enforcement_level=EnforcementLevel.ADVISORY,
    policies=[
        vm_location_checker,
    ],
)
