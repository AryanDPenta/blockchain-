// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Plantation {

    address public admin;

    constructor() {
        admin = msg.sender;
    }

    struct PlantationData {
        uint id;
        address planter;
        string ipfsHash;
        bool verified;
        bool approved;
    }

    uint public plantationCount;

    mapping(uint => PlantationData) public plantations;

    mapping(address => bool) public verifiers;

    // EVENTS (important for backend/frontend tracking)
    event PlantationUploaded(uint id, address planter, string ipfsHash);
    event PlantationVerified(uint id, address verifier);
    event PlantationApproved(uint id);

    modifier onlyAdmin() {
        require(msg.sender == admin, "Not admin");
        _;
    }

    modifier onlyVerifier() {
        require(verifiers[msg.sender], "Not verifier");
        _;
    }

    // ADMIN adds verifier
    function addVerifier(address _verifier) public onlyAdmin {
        verifiers[_verifier] = true;
    }

    // USER uploads plantation
    function uploadPlantation(string memory _ipfsHash) public {
        plantationCount++;

        plantations[plantationCount] = PlantationData({
            id: plantationCount,
            planter: msg.sender,
            ipfsHash: _ipfsHash,
            verified: false,
            approved: false
        });

        emit PlantationUploaded(plantationCount, msg.sender, _ipfsHash);
    }

    // VERIFIER verifies plantation
    function verifyPlantation(uint _id) public onlyVerifier {
        PlantationData storage p = plantations[_id];

        require(!p.verified, "Already verified");

        p.verified = true;

        emit PlantationVerified(_id, msg.sender);
    }

    // ADMIN approves plantation
    function approvePlantation(uint _id) public onlyAdmin {
        PlantationData storage p = plantations[_id];

        require(p.verified, "Not verified yet");
        require(!p.approved, "Already approved");

        p.approved = true;

        emit PlantationApproved(_id);
    }
}